# Hotel Management System (Python + MySQL)

A menu-driven program to manage hotel bookings, customers, billing,
room availability, and staff — with an admin login panel.

This matches exactly what is written on the resume, so every point
below has real, working code behind it.

---

## What it does

1. **Add & manage customers** — store name, phone, email, address
2. **Book a room** — pick from available rooms, assign to a customer
3. **View available rooms** — live list of free rooms
4. **Checkout & automated billing** — calculates total days stayed
   and total bill automatically, can save bill as a text file
5. **Search customers** by name
6. **Admin Panel (login protected)**:
   - View/add/remove staff
   - Change room prices
   - View occupancy report (how many rooms occupied vs free)
   - View all customers

---

## How it works (simple explanation)

1. **Database (MySQL)** — stores all data in tables: `customers`,
   `rooms`, `bookings`, `bills`, `staff`, `admins`. Set up once using
   `sql/create_database.sql`.
2. **CRUD Operations** — `customers.py`, `rooms.py`, and `staff.py`
   each have functions to Create, Read, Update, and Delete records.
3. **SQL Injection Prevention** — every database query uses
   placeholders (`%s`) with values passed separately, instead of
   joining text into the SQL string. This is the standard, correct
   way to stop SQL injection. `validators.py` adds a second layer
   that rejects suspicious-looking input before it even reaches the
   database.
4. **Automated Billing** — `billing.py` calculates
   `total_days x price_per_day` automatically when a guest checks
   out, and can print or save the bill.
5. **Admin Panel & Login** — `auth.py` stores admin passwords as
   SHA-256 hashes (never plain text) and checks them on login before
   letting anyone into the Admin Panel.
6. **Room Availability Tracking** — booking a room marks it
   unavailable instantly; checking out marks it available again.

---

## Files in this project

| File | What it does |
|---|---|
| `sql/create_database.sql` | Creates the database and all tables, with sample rooms |
| `db_config.py` | Database connection settings (host, user, password) |
| `db.py` | Opens a database connection |
| `validators.py` | Checks input is valid and not suspicious (extra SQL-injection safety) |
| `customers.py` | Add, view, search, update, delete customers |
| `rooms.py` | View rooms, check availability, change prices, occupancy report |
| `bookings.py` | Book a room, checkout |
| `billing.py` | Calculate and generate the bill |
| `staff.py` | Add, view, remove staff |
| `auth.py` | Admin account creation and login (password hashing) |
| `main.py` | The menu program that ties everything together — **run this file** |

---

## How to run it

```bash
# Step 1: Install MySQL/MariaDB server if not already installed
sudo apt-get install -y mariadb-server
sudo service mariadb start

# Step 2: Create a database user (matches db_config.py)
mysql -u root -e "CREATE USER 'hotel_user'@'localhost' IDENTIFIED BY 'hotel_pass123'; GRANT ALL PRIVILEGES ON hotel_db.* TO 'hotel_user'@'localhost'; FLUSH PRIVILEGES;"

# Step 3: Create the database and tables
mysql -u root < sql/create_database.sql

# Step 4: Install the Python MySQL connector
pip install mysql-connector-python

# Step 5: Run the program
python3 main.py
```

The first time you open the Admin Panel (option 6), it will ask you
to create an admin username and password, since no admin exists yet.

---

## Teaching tips (for explaining to Bhavana)

- Start with `sql/create_database.sql` — explain the tables and how
  they connect to each other (a booking links a customer to a room).
- Walk through `main.py` top to bottom — it's the "control center"
  that calls functions from the other files.
- Have her run the program herself: add a customer, book a room,
  checkout and see the bill generated automatically.
- Good interview talking points:
  - "I used parameterized queries (placeholders) everywhere instead
    of building SQL strings directly, which is the standard defense
    against SQL injection."
  - "Admin passwords are stored as hashes, never in plain text."
  - "Booking a room and checking out automatically updates room
    availability in real time."
  - "The billing is calculated automatically based on days stayed,
    not entered manually."

---

## Possible next steps (if she wants to extend it later)

- Turn this into a web app using Flask instead of a command-line menu
- Add email/SMS notification on booking confirmation
- Generate the bill as a proper PDF instead of a text file
