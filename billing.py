"""
billing.py
----------
Automated billing: calculates the number of days stayed and the
total amount owed, saves the bill to the database, and can print or
save it as a text file.
"""

from db import get_connection


def generate_bill(booking, check_out_date):
    check_in_date = booking["check_in"]
    total_days = (check_out_date - check_in_date).days
    if total_days <= 0:
        total_days = 1  # minimum one day charged

    total_amount = float(booking["price_per_day"]) * total_days

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO bills (booking_id, total_days, total_amount) VALUES (%s, %s, %s)",
        (booking["booking_id"], total_days, total_amount),
    )
    conn.commit()
    bill_id = cursor.lastrowid
    cursor.close()
    conn.close()

    return {
        "bill_id": bill_id,
        "booking_id": booking["booking_id"],
        "room_number": booking["room_number"],
        "check_in": check_in_date,
        "check_out": check_out_date,
        "total_days": total_days,
        "price_per_day": booking["price_per_day"],
        "total_amount": total_amount,
    }


def format_bill_text(bill, customer_name):
    lines = [
        "=" * 40,
        "          HOTEL BILL / RECEIPT",
        "=" * 40,
        f"Bill ID       : {bill['bill_id']}",
        f"Booking ID    : {bill['booking_id']}",
        f"Customer      : {customer_name}",
        f"Room Number   : {bill['room_number']}",
        f"Check-in Date : {bill['check_in']}",
        f"Check-out Date: {bill['check_out']}",
        f"Total Days    : {bill['total_days']}",
        f"Price/Day     : Rs. {bill['price_per_day']}",
        "-" * 40,
        f"TOTAL AMOUNT  : Rs. {bill['total_amount']:.2f}",
        "=" * 40,
    ]
    return "\n".join(lines)


def save_bill_to_file(bill, customer_name, folder="bills"):
    import os
    os.makedirs(folder, exist_ok=True)
    filename = f"{folder}/bill_room{bill['room_number']}_{bill['bill_id']}.txt"
    with open(filename, "w") as f:
        f.write(format_bill_text(bill, customer_name))
    return filename
