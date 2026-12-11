"""
db.py
-----
Small helper to open a database connection using the settings in
db_config.py. Kept in its own file so every other file can reuse it
the same way instead of repeating connection code.
"""

import mysql.connector
from db_config import DB_CONFIG


def get_connection():
    """Returns a new live connection to the hotel_db database."""
    return mysql.connector.connect(**DB_CONFIG)
