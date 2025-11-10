import mysql.connector
import hashlib

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",              # <-- your MySQL username
        password="Rajathi@@@555", # <-- your MySQL password
        database="client_support"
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
