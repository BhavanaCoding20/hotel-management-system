"""
rooms.py
--------
Manage hotel rooms: list, check availability, and let the admin
change room prices.
"""

from db import get_connection


def get_all_rooms():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM rooms ORDER BY room_number")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def get_available_rooms():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM rooms WHERE is_available = 1 ORDER BY room_number")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def get_room_by_number(room_number):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM rooms WHERE room_number = %s", (room_number,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row


def set_room_availability(room_id, is_available: bool):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE rooms SET is_available = %s WHERE room_id = %s",
        (1 if is_available else 0, room_id),
    )
    conn.commit()
    cursor.close()
    conn.close()


def set_room_price(room_number, new_price):
    """Admin-only action: change the daily price of a room."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE rooms SET price_per_day = %s WHERE room_number = %s",
        (new_price, room_number),
    )
    conn.commit()
    updated = cursor.rowcount > 0
    cursor.close()
    conn.close()
    return updated


def get_occupancy_summary():
    """Returns (total_rooms, occupied_rooms, available_rooms)."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM rooms")
    total = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM rooms WHERE is_available = 0")
    occupied = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return total, occupied, total - occupied
