"""
validators.py
--------------
Simple input validation helpers.

Why this file matters for the "prevents SQL injection" claim:
1. Every database query in this project uses parameterized queries
   (placeholders like %s, with values passed separately) instead of
   building SQL strings by joining text together. This is the main
   real defense against SQL injection - it stops user input from
   ever being treated as SQL code.
2. These validators add a second layer on top: they reject obviously
   bad or suspicious input (like SQL keywords or special characters)
   before it even reaches the database, and make sure numbers/dates
   are actually valid before using them.
"""

import re
from datetime import datetime

# Characters/keywords that are a red flag if typed into a plain name
# or phone field. This is a basic extra safety check, not the main
# defense (parameterized queries are the main defense).
SUSPICIOUS_PATTERNS = [
    r"--", r";", r"/\*", r"\*/", r"\bDROP\b", r"\bDELETE\b",
    r"\bUNION\b", r"\bSELECT\b", r"\bINSERT\b", r"\bUPDATE\b",
]


def looks_suspicious(value: str) -> bool:
    """Returns True if the text contains obvious SQL-injection-style patterns."""
    upper_value = value.upper()
    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern, upper_value):
            return True
    return False


def validate_name(name: str) -> bool:
    name = name.strip()
    if not name or len(name) > 100:
        return False
    if looks_suspicious(name):
        return False
    # Allow letters, spaces, dots, apostrophes only
    return bool(re.fullmatch(r"[A-Za-z .'\-]+", name))


def validate_phone(phone: str) -> bool:
    phone = phone.strip()
    return bool(re.fullmatch(r"[0-9]{10}", phone))


def validate_email(email: str) -> bool:
    email = email.strip()
    if not email:
        return True  # email is optional
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))


def validate_price(price_str: str):
    """Returns float price if valid and positive, else None."""
    try:
        price = float(price_str)
        if price <= 0:
            return None
        return price
    except ValueError:
        return None


def validate_date(date_str: str):
    """Returns a date object if the string is a valid YYYY-MM-DD date, else None."""
    try:
        return datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
    except ValueError:
        return None
