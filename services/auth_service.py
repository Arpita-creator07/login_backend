import pydoc
import pyodbc
from database.db import get_connection
from utils.security import hash_password, check_password
from services.otp_service import generate_otp
from services.email_service import send_otp
from datetime import datetime

def register_user(email, password):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Users (email, password_hash) VALUES (?, ?)",
            email, hash_password(password)
        )
        conn.commit()
        conn.close()
        return True

    except pyodbc.IntegrityError:
        return False

def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT password_hash FROM Users WHERE email = ?", email
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        return check_password(password, row[0])
    return False

def forgot_password(email):
    otp, expiry = generate_otp()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE Users SET otp = ?, otp_expiry = ? WHERE email = ?",
        otp, expiry, email
    )
    conn.commit()
    conn.close()
    send_otp(email, otp)

def reset_password(email, otp, new_password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT otp, otp_expiry FROM Users WHERE email = ?", email
    )
    row = cursor.fetchone()
    if row and row[0] == otp and row[1] > datetime.now():
        cursor.execute(
            "UPDATE Users SET password_hash = ?, otp = NULL, otp_expiry = NULL WHERE email = ?",
            hash_password(new_password), email
        )
        conn.commit()
        conn.close()
        return True
    conn.close()
    return False
