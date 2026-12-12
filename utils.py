
import mysql.connector
import hashlib
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def verify_user(username, password, role):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    hashed_pw = hash_password(password)

    cursor.execute("""
        SELECT * FROM users WHERE username=%s AND hashed_password=%s AND role=%s
    """, (username, hashed_pw, role))

    result = cursor.fetchone()
    conn.close()

    return result
