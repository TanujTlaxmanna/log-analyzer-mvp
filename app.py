import streamlit as st
import pandas as pd
import numpy as np

# ---------------------------------
# APP CONFIG
# ---------------------------------
st.set_page_config(page_title="LOG Analyzer", layout="wide")
st.title("🛡️ LOG Analyzer Dashboard")

ROWS = 500

# ---------------------------------
# DATA GENERATION FUNCTIONS
# ---------------------------------
def user_logins():
    return pd.DataFrame({
        "user_id": np.random.randint(1000, 2000, ROWS),
        "login_count": np.random.randint(1, 20, ROWS),
        "ip_address": np.random.randint(1000000000, 9999999999, ROWS),
        "login_status": np.random.choice(["SUCCESS", "FAILURE"], ROWS),
        "server_id": np.random.choice(["S1", "S2", "S3"], ROWS)
    })

def session_duration():
    return pd.DataFrame({
        "user_id": np.random.randint(1000, 2000, ROWS),
        "session_minutes": np.random.randint(1, 600, ROWS),
        "browser": np.random.choice(["Chrome", "Firefox", "Edge", "Safari"], ROWS),
        "device": np.random.choice(["Desktop", "Mobile"], ROWS),
        "server_load": np.random.uniform(0.1, 0.9, ROWS)
    })

def unauth_access():
    return pd.DataFrame({
        "ip_address": np.random.randint(1000000000, 9999999999, ROWS),
        "attempts": np.random.randint(1, 50, ROWS),
        "attack_type": np.random.choice(["BruteForce", "SQLInjection", "XSS"], ROWS),
        "blocked": np.random.choice(["Yes", "No"], ROWS),
        "server_id": np.random.choice(["S1", "S2", "S3"], ROWS)
    })

def dos_requests():
    return pd.DataFrame({
        "ip_address": np.random.randint(1000000000, 9999999999, ROWS),
        "request_count": np.random.randint(100, 5000, ROWS),
        "request_type": np.random.choice(["BLANK", "DOS"], ROWS),
        "response_code": np.random.choice([200, 400, 403, 500], ROWS),
        "server_id": np.random.choice(["S1", "S2", "S3"], ROWS)
    })

def service_usage():
    return pd.DataFrame({
        "user_id": np.random.randint(1000, 2000, ROWS),
        "service_name": np.random.choice(["Auth", "Payments", "Search", "Profile"], ROWS),
        "usage_count": np.random.randint(1, 100, ROWS),
        "latency_ms": np.random.randint(10, 500, ROWS),
        "status": np.random.choice(["OK", "ERROR"], ROWS)
    })

# ---------------------------------
# SIDEBAR CONTROLS
# ---------------------------------
st.sidebar.header("Controls")

log_type = st.sidebar.selectbox(
    "Select Log Type",
    [
        "User Login Count",
        "Session Duration",
        "Unauth Access Attempts",
        "DOS / Blank Requests",
        "Service Usage"
    ]
)

generate = st.sidebar.button("Generate Logs")

# ---------------------------------
# DATA SELECTION
# ---------------------------------
if not generate:
    st.info("Click **Generate Logs** from the sidebar to begin.")
    st.stop()

if log_type == "User Login Count":
    df = user_logins()
elif log_type == "Session Duration":
    df = session_duration()
elif log_type == "Unauth Access Attempts":
    df = unauth_access()
elif log_type == "DOS / Blank Requests":
    df = dos_requests()
else:
    df = service_usage()

# ---------------------------------
# DISPLAY DATA
# ---------------------------------
st.subheader(f"📄 {log_type}")
st.dataframe(df, use_container_width=True)

# ---------------------------------
# METRICS
# ---------------------------------
st.subheader("📊 Quick Metrics")

col1, col2, col3 = st.columns(3)
col1.metric("Total Records", len(df))
col2.metric("Unique IDs", df.iloc[:, 0].nunique())
col3.metric("Total Columns", df.shape[1])

# ---------------------------------
# BASIC ANALYSIS
# ---------------------------------
st.subheader("📈 Basic Analysis")

st.write("🔹 Descriptive Statistics")
st.write(df.describe(include="all"))

st.write("🔹 Null Values Per Column")
st.write(df.isnull().sum())

st.write("🔹 Top 10 Values (First Column)")
st.write(df.iloc[:, 0].value_counts().head(10))
