
import mysql.connector
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = conn.cursor()

# Create database
cursor.execute("DROP DATABASE IF EXISTS client_support")
cursor.execute("CREATE DATABASE client_support")
cursor.execute("USE client_support")

# Create tables
cursor.execute("""
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    hashed_password VARCHAR(256),
    role VARCHAR(20)
)
""")

cursor.execute("""
CREATE TABLE client_queries (
    query_id INT AUTO_INCREMENT PRIMARY KEY,
    mail_id VARCHAR(100),
    mobile_number VARCHAR(20),
    query_heading VARCHAR(255),
    query_description TEXT,
    query_category VARCHAR(50),
    status VARCHAR(20) DEFAULT 'Open',
    query_created_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    query_closed_time DATETIME
)
""")

print("Database and tables created successfully!")

conn.close()
