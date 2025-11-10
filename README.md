# 💬 Client Query Management System  
**Organizing, Tracking, and Closing Support Queries**

---

## 📘 Project Overview  
The **Client Query Management System** is a web application built with **Python**, **Streamlit**, and **MySQL**.  
Clients can submit queries and support staff can manage, filter, close, and analyze them — improving response time and tracking support performance.

---

## 🎯 Objectives  
- Allow clients to submit support queries via a Streamlit web form.  
- Enable support staff to view, filter, and close queries in real time.  
- Provide analytics dashboards with statistics like open/closed queries and resolution times.  
- Support import/export of query data using CSV files.

---

## 🧠 Skills You’ll Learn  
- Python & Streamlit web app development  
- MySQL database creation and querying  
- Pandas for CSV & data processing  
- Data visualization in Streamlit  
- Secure authentication using SHA-256 hashing

---

## 🧩 Key Features  
- ✅ Secure login system (Client & Support roles)  
- ✅ Real-time query submission and tracking  
- ✅ Auto timestamps for creation and closure  
- ✅ Filter queries by status and category  
- ✅ CSV import & export (bulk upload / report download)  
- ✅ Visual analytics (status counts, categories, avg resolution time)  
- ✅ Simple Galaxy-themed UI background

---

## 🗂️ Project Folder Structure

```text
Client_Query_Management_System/
│
├── app.py                     # Main Streamlit application
├── utils.py                   # DB connection, hashing, user verification
├── db_setup.py                # Creates database and tables
├── Database_creation.sql      # SQL script to create DB/tables manually
├── requirements.txt           # Python dependencies
├── sample_queries.csv         # Example CSV for import testing
├── README.md                  # This file (project documentation)
├── .gitignore                 # Files/folders to ignore (e.g., .venv)
│
├── screenshot_home.png        # Screenshot: Client submission / login page
└── screenshot_dashboard.png   # Screenshot: Support dashboard & analytics

---

### 🧑‍💻 Author
**Name:** Rajathi  
**Project:** Client Query Management System  
**Developed for:** GUVI Mini Project  
**Date:** November 2025  

---

### 📜 License
This project is licensed under the **MIT License**.
You are free to use, modify, and distribute it for educational or personal use.
