"""
customers.py
------------
CRUD (Create, Read, Update, Delete) operations for customers.
All queries use parameterized placeholders (%s) - values are never
glued directly into the SQL text, which is what prevents SQL
injection.
"""

from db import get_connection


def add_customer(name, phone, email, address):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO customers (name, phone, email, address) VALUES (%s, %s, %s, %s)",
        (name, phone, email, address),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


def get_all_customers():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM customers ORDER BY customer_id")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def search_customer_by_name(name):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM customers WHERE name LIKE %s", (f"%{name}%",)
    )
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def update_customer(customer_id, name=None, phone=None, email=None, address=None):
    conn = get_connection()
    cursor = conn.cursor()
    fields, values = [], []
    if name:
        fields.append("name = %s")
        values.append(name)
    if phone:
        fields.append("phone = %s")
        values.append(phone)
    if email:
        fields.append("email = %s")
        values.append(email)
    if address:
        fields.append("address = %s")
        values.append(address)
    if not fields:
        cursor.close()
        conn.close()
        return False
    values.append(customer_id)
    query = f"UPDATE customers SET {', '.join(fields)} WHERE customer_id = %s"
    cursor.execute(query, tuple(values))
    conn.commit()
    updated = cursor.rowcount > 0
    cursor.close()
    conn.close()
    return updated


def delete_customer(customer_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM customers WHERE customer_id = %s", (customer_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    cursor.close()
    conn.close()
    return deleted
