"""
staff.py
--------
CRUD operations for hotel staff records (admin-only in the menu).
"""

from db import get_connection


def add_staff(name, role, phone, salary):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO staff (name, role, phone, salary) VALUES (%s, %s, %s, %s)",
        (name, role, phone, salary),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


def get_all_staff():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM staff ORDER BY staff_id")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def delete_staff(staff_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM staff WHERE staff_id = %s", (staff_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    cursor.close()
    conn.close()
    return deleted
