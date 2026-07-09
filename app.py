import streamlit as st
import pandas as pd
from datetime import datetime
from utils import get_connection, hash_password, verify_user

# --- Streamlit page setup ---
st.set_page_config(page_title="Client Query Management System", layout="wide")

# --- Background and Simple UI Style ---
page_bg_img = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?auto=format&fit=crop&w=1950&q=80");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

[data-testid="stHeader"], [data-testid="stSidebar"] {
    background-color: rgba(0, 0, 0, 0.6);
}

h1, h2, h3, h4, h5, h6, p, label, span {
    color: #FFFFFF !important;
}

div.stButton > button {
    background-color: #2e2b5f;
    color: white;
    border-radius: 6px;
    border: none;
    padding: 0.5em 1em;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #4e49a1;
    color: white;
}
</style>
"""
st.markdown(page_bg_img, unsafe_allow_html=True)

st.title("💬 Client Query Management System")

# --- Sidebar Menu ---
menu = ["Login", "Register"]
choice = st.sidebar.selectbox("Menu", menu)

# --- Register Page ---
if choice == "Register":
    st.subheader("🧾 Create New Account")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Client", "Support"])

    if st.button("Register"):
        if not username or not password:
            st.warning("⚠️ Username and password cannot be empty.")
        else:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, hashed_password, role) VALUES (%s, %s, %s)",
                (username, hash_password(password), role),
            )
            conn.commit()
            conn.close()
            st.success("✅ Registration successful! Please login now.")

# --- Login Page ---
elif choice == "Login":
    st.subheader("🔐 Login to Continue")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Client", "Support"])

    if st.button("Login"):
        user = verify_user(username, password, role)
        if user:
            st.session_state["logged_in"] = True
            st.session_state["role"] = role
            st.session_state["username"] = username
            st.success(f"Welcome {username}! You are logged in as {role}.")
            st.rerun()
        else:
            st.error("❌ Invalid credentials or role.")

# --- After Login ---
if "logged_in" in st.session_state and st.session_state["logged_in"]:
    role = st.session_state["role"]
    username = st.session_state["username"]

    # --- Logout Button ---
    if st.sidebar.button("🚪 Logout"):
        st.session_state.clear()
        st.rerun()

    # --- CLIENT PAGE ---
    if role == "Client":
        st.subheader("📩 Submit New Query")

        mail_id = st.text_input("Email ID")
        mobile_number = st.text_input("Mobile Number")
        query_heading = st.text_input("Query Heading")
        query_description = st.text_area("Query Description")
        query_category = st.selectbox("Query Category", ["Technical", "Billing", "Access", "Other"])

        if st.button("Submit Query"):
            if not (mail_id and mobile_number and query_heading and query_description):
                st.warning("⚠️ Please fill in all fields before submitting.")
            else:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute(
                    """
                    INSERT INTO client_queries 
                    (mail_id, mobile_number, query_heading, query_description, status, query_created_time, query_closed_time, query_category)
                    VALUES (%s, %s, %s, %s, 'Open', %s, NULL, %s)
                    """,
                    (mail_id, mobile_number, query_heading, query_description, datetime.now(), query_category),
                )
                conn.commit()
                conn.close()
                st.success("✅ Query submitted successfully!")

    # --- SUPPORT DASHBOARD ---
    elif role == "Support":
        st.subheader("🧰 Support Dashboard")

        # Load data
        conn = get_connection()
        df = pd.read_sql("SELECT * FROM client_queries", conn)
        conn.close()

        # Filters
        status_filter = st.selectbox("Filter by Status", ["All", "Open", "Closed"])
        if status_filter != "All":
            df = df[df["status"] == status_filter]

        st.dataframe(df)

        # --- Close a Query ---
        query_id = st.number_input("Enter Query ID to close", min_value=1, step=1)
        if st.button("Close Query"):
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE client_queries
                SET status='Closed', query_closed_time=%s
                WHERE query_id=%s
                """,
                (datetime.now(), query_id),
            )
            conn.commit()
            conn.close()
            st.success("✅ Query closed successfully!")
            st.rerun()

        # --- CSV Import/Export ---
        st.subheader("📂 Import / Export Queries")

        uploaded_file = st.file_uploader("Upload CSV to import queries", type=["csv"])
        if uploaded_file and st.button("📥 Import CSV"):
            df_import = pd.read_csv(uploaded_file)
            df_import = df_import.fillna("")
            conn = get_connection()
            cursor = conn.cursor()
            for _, row in df_import.iterrows():
                cursor.execute(
                    """
                    INSERT INTO client_queries
                    (mail_id, mobile_number, query_heading, query_description, status, query_created_time, query_closed_time, query_category)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        row.get("mail_id", ""),
                        row.get("mobile_number", ""),
                        row.get("query_heading", ""),
                        row.get("query_description", ""),
                        row.get("status", "Open"),
                        row.get("query_created_time", datetime.now()),
                        None if row.get("query_closed_time", "") == "" else row.get("query_closed_time"),
                        row.get("query_category", "Other"),
                    ),
                )
            conn.commit()
            conn.close()
            st.success("✅ CSV imported successfully!")
            st.rerun()

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Export Queries as CSV",
            data=csv,
            file_name="client_queries_export.csv",
            mime="text/csv",
        )

        # --- Analytics Section ---
        st.subheader("📊 Query Analytics")

        if not df.empty:
            df["query_created_time"] = pd.to_datetime(df["query_created_time"], errors="coerce")
            df["query_closed_time"] = pd.to_datetime(df["query_closed_time"], errors="coerce")

            # Chart 1: Open vs Closed
            st.write("### 📈 Query Status Overview")
            status_count = df["status"].value_counts().reset_index()
            status_count.columns = ["Status", "Count"]
            st.bar_chart(status_count.set_index("Status"))

            # Chart 2: Category Distribution
            if "query_category" in df.columns:
                st.write("### 📊 Query Category Distribution")
                st.bar_chart(df["query_category"].value_counts())

            # Average Resolution Time
            df_closed = df[df["status"] == "Closed"].copy()
            if not df_closed.empty:
                df_closed["resolution_time"] = df_closed["query_closed_time"] - df_closed["query_created_time"]
                avg_res_time = df_closed["resolution_time"].mean()
                st.info(f"⏱️ Average resolution time: {avg_res_time}")
            else:
                st.info("No closed queries yet to calculate average resolution time.")
        else:
            st.warning("No queries found in the database.")
