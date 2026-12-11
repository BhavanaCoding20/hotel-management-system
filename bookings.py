"""
bookings.py
-----------
Handles booking a room for a customer, and checking out (which marks
the room as available again and triggers bill generation).
"""

from datetime import date
from db import get_connection
from rooms import set_room_availability, get_room_by_number


def book_room(customer_id, room_id, check_in_date):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO bookings (customer_id, room_id, check_in, status) "
        "VALUES (%s, %s, %s, 'Checked-in')",
        (customer_id, room_id, check_in_date),
    )
    conn.commit()
    booking_id = cursor.lastrowid
    cursor.close()
    conn.close()

    set_room_availability(room_id, is_available=False)
    return booking_id


def get_active_bookings():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT b.booking_id, c.name AS customer_name, r.room_number,
               r.price_per_day, b.check_in
        FROM bookings b
        JOIN customers c ON b.customer_id = c.customer_id
        JOIN rooms r ON b.room_id = r.room_id
        WHERE b.status = 'Checked-in'
        ORDER BY b.booking_id
        """
    )
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def get_booking_by_id(booking_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        """
        SELECT b.booking_id, b.customer_id, b.room_id, b.check_in, b.status,
               r.price_per_day, r.room_number
        FROM bookings b
        JOIN rooms r ON b.room_id = r.room_id
        WHERE b.booking_id = %s
        """,
        (booking_id,),
    )
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row


def checkout(booking_id, check_out_date=None):
    """Marks a booking as checked out and frees up the room."""
    booking = get_booking_by_id(booking_id)
    if not booking or booking["status"] == "Checked-out":
        return None

    check_out_date = check_out_date or date.today()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE bookings SET check_out = %s, status = 'Checked-out' "
        "WHERE booking_id = %s",
        (check_out_date, booking_id),
    )
    conn.commit()
    cursor.close()
    conn.close()

    set_room_availability(booking["room_id"], is_available=True)
    return booking, check_out_date
