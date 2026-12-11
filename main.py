"""
main.py
-------
The main menu-driven program for the Hotel Management System.
Run this file to use the system:

    python3 main.py

Make sure you have already run the SQL setup file once:
    mysql -u root -p < sql/create_database.sql
"""

from datetime import date

import customers as customers_db
import rooms as rooms_db
import bookings as bookings_db
import billing
import staff as staff_db
import auth
from validators import (
    validate_name, validate_phone, validate_email,
    validate_price, validate_date,
)


def print_header(title):
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)


def guest_menu():
    while True:
        print_header("HOTEL MANAGEMENT SYSTEM - MAIN MENU")
        print("1. Add New Customer")
        print("2. Book a Room")
        print("3. View Available Rooms")
        print("4. Checkout & Generate Bill")
        print("5. Search Customer")
        print("6. Admin Panel (login required)")
        print("0. Exit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_customer_flow()
        elif choice == "2":
            book_room_flow()
        elif choice == "3":
            view_available_rooms()
        elif choice == "4":
            checkout_flow()
        elif choice == "5":
            search_customer_flow()
        elif choice == "6":
            admin_panel_flow()
        elif choice == "0":
            print("Thank you for using the Hotel Management System. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")


def add_customer_flow():
    print_header("ADD NEW CUSTOMER")
    name = input("Name: ").strip()
    if not validate_name(name):
        print("Invalid name. Use only letters and spaces.")
        return
    phone = input("Phone (10 digits): ").strip()
    if not validate_phone(phone):
        print("Invalid phone number. Must be exactly 10 digits.")
        return
    email = input("Email (optional): ").strip()
    if not validate_email(email):
        print("Invalid email format.")
        return
    address = input("Address: ").strip()

    customer_id = customers_db.add_customer(name, phone, email, address)
    print(f"Customer added successfully! Customer ID: {customer_id}")


def book_room_flow():
    print_header("BOOK A ROOM")
    available = rooms_db.get_available_rooms()
    if not available:
        print("No rooms available right now.")
        return

    print("Available Rooms:")
    for r in available:
        print(f"  Room {r['room_number']} ({r['room_type']}) - "
              f"Rs.{r['price_per_day']}/day")

    try:
        customer_id = int(input("Enter Customer ID: ").strip())
    except ValueError:
        print("Invalid Customer ID.")
        return

    room_number = input("Enter Room Number to book: ").strip()
    room = rooms_db.get_room_by_number(room_number)
    if not room or not room["is_available"]:
        print("Room not available or does not exist.")
        return

    check_in_str = input(f"Check-in date (YYYY-MM-DD) [default today]: ").strip()
    check_in_date = validate_date(check_in_str) if check_in_str else date.today()
    if check_in_date is None:
        print("Invalid date format.")
        return

    booking_id = bookings_db.book_room(customer_id, room["room_id"], check_in_date)
    print(f"Room booked successfully! Booking ID: {booking_id}")


def view_available_rooms():
    print_header("AVAILABLE ROOMS")
    rooms = rooms_db.get_available_rooms()
    if not rooms:
        print("No rooms available right now.")
        return
    for r in rooms:
        print(f"Room {r['room_number']} | {r['room_type']} | Rs.{r['price_per_day']}/day")


def checkout_flow():
    print_header("CHECKOUT & BILLING")
    active = bookings_db.get_active_bookings()
    if not active:
        print("No active bookings right now.")
        return

    print("Active Bookings:")
    for b in active:
        print(f"  Booking {b['booking_id']} | {b['customer_name']} | "
              f"Room {b['room_number']} | Since {b['check_in']}")

    try:
        booking_id = int(input("Enter Booking ID to checkout: ").strip())
    except ValueError:
        print("Invalid Booking ID.")
        return

    booking = bookings_db.get_booking_by_id(booking_id)
    if not booking:
        print("Booking not found.")
        return

    result = bookings_db.checkout(booking_id)
    if result is None:
        print("This booking is already checked out.")
        return

    booking, check_out_date = result
    bill = billing.generate_bill(booking, check_out_date)

    customer = next(
        (c for c in customers_db.get_all_customers()
         if c["customer_id"] == booking["customer_id"]),
        {"name": "Unknown"},
    )

    bill_text = billing.format_bill_text(bill, customer["name"])
    print("\n" + bill_text)

    save = input("\nSave bill to file? (y/n): ").strip().lower()
    if save == "y":
        filename = billing.save_bill_to_file(bill, customer["name"])
        print(f"Bill saved to {filename}")


def search_customer_flow():
    print_header("SEARCH CUSTOMER")
    name = input("Enter name to search: ").strip()
    results = customers_db.search_customer_by_name(name)
    if not results:
        print("No matching customers found.")
        return
    for c in results:
        print(f"ID {c['customer_id']} | {c['name']} | {c['phone']} | {c['email']}")


def admin_panel_flow():
    print_header("ADMIN LOGIN")
    if not auth.admin_exists():
        print("No admin account found. Let's create one.")
        username = input("Choose admin username: ").strip()
        password = input("Choose admin password: ").strip()
        auth.create_admin(username, password)
        print("Admin account created. Please login now.")

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if not auth.login(username, password):
        print("Incorrect username or password. Access denied.")
        return

    print("Login successful! Welcome to the Admin Panel.")
    admin_menu()


def admin_menu():
    while True:
        print_header("ADMIN PANEL")
        print("1. View All Staff")
        print("2. Add Staff")
        print("3. Remove Staff")
        print("4. Change Room Price")
        print("5. View Occupancy Report")
        print("6. View All Customers")
        print("0. Back to Main Menu")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            for s in staff_db.get_all_staff():
                print(f"ID {s['staff_id']} | {s['name']} | {s['role']} | "
                      f"{s['phone']} | Salary: Rs.{s['salary']}")
        elif choice == "2":
            name = input("Staff Name: ").strip()
            if not validate_name(name):
                print("Invalid name.")
                continue
            role = input("Role (e.g. Manager, Receptionist): ").strip()
            phone = input("Phone: ").strip()
            if not validate_phone(phone):
                print("Invalid phone number.")
                continue
            salary = validate_price(input("Salary: ").strip())
            if salary is None:
                print("Invalid salary amount.")
                continue
            staff_id = staff_db.add_staff(name, role, phone, salary)
            print(f"Staff added. Staff ID: {staff_id}")
        elif choice == "3":
            try:
                staff_id = int(input("Staff ID to remove: ").strip())
            except ValueError:
                print("Invalid ID.")
                continue
            if staff_db.delete_staff(staff_id):
                print("Staff removed.")
            else:
                print("Staff ID not found.")
        elif choice == "4":
            room_number = input("Room Number: ").strip()
            new_price = validate_price(input("New price per day: ").strip())
            if new_price is None:
                print("Invalid price.")
                continue
            if rooms_db.set_room_price(room_number, new_price):
                print("Room price updated.")
            else:
                print("Room not found.")
        elif choice == "5":
            total, occupied, available = rooms_db.get_occupancy_summary()
            print(f"Total Rooms: {total} | Occupied: {occupied} | Available: {available}")
            if total:
                print(f"Occupancy Rate: {occupied / total * 100:.1f}%")
        elif choice == "6":
            for c in customers_db.get_all_customers():
                print(f"ID {c['customer_id']} | {c['name']} | {c['phone']} | {c['email']}")
        elif choice == "0":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    guest_menu()
