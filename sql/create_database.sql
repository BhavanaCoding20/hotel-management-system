-- create_database.sql
-- Creates the hotel_db database and all tables needed for the
-- Hotel Management System project.
--
-- Run this once before using the program:
--   mysql -u root -p < sql/create_database.sql

CREATE DATABASE IF NOT EXISTS hotel_db;
USE hotel_db;

-- Rooms available in the hotel
CREATE TABLE IF NOT EXISTS rooms (
    room_id INT AUTO_INCREMENT PRIMARY KEY,
    room_number VARCHAR(10) NOT NULL UNIQUE,
    room_type VARCHAR(30) NOT NULL,       -- Single, Double, Deluxe, Suite
    price_per_day DECIMAL(10,2) NOT NULL,
    is_available TINYINT(1) NOT NULL DEFAULT 1
);

-- Customers / guests
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(15) NOT NULL,
    email VARCHAR(100),
    address VARCHAR(200)
);

-- Bookings linking customers to rooms
CREATE TABLE IF NOT EXISTS bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    room_id INT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE,
    status VARCHAR(20) NOT NULL DEFAULT 'Checked-in',  -- Checked-in, Checked-out
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (room_id) REFERENCES rooms(room_id)
);

-- Bills generated at checkout
CREATE TABLE IF NOT EXISTS bills (
    bill_id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id INT NOT NULL,
    total_days INT NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    generated_on DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
);

-- Staff records
CREATE TABLE IF NOT EXISTS staff (
    staff_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    role VARCHAR(50) NOT NULL,         -- Manager, Receptionist, Housekeeping, etc.
    phone VARCHAR(15),
    salary DECIMAL(10,2)
);

-- Admin login credentials (for Admin Panel access)
CREATE TABLE IF NOT EXISTS admins (
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL
);

-- Sample rooms so the program has data to show immediately
INSERT IGNORE INTO rooms (room_number, room_type, price_per_day, is_available) VALUES
('101', 'Single', 1200.00, 1),
('102', 'Single', 1200.00, 1),
('201', 'Double', 2000.00, 1),
('202', 'Double', 2000.00, 1),
('301', 'Deluxe', 3500.00, 1),
('401', 'Suite', 6000.00, 1);
