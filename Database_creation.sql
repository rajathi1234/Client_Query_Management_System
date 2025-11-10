CREATE DATABASE client_support;
USE client_support;

-- 1️⃣ Users Table
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    hashed_password VARCHAR(256),
    role VARCHAR(20)  -- 'Client' or 'Support'
);

-- 2️⃣ Client Queries Table (with Category column added)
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
);
