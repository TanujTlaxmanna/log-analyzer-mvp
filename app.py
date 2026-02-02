import streamlit as st
import pandas as pd
import numpy as np
from ydata_profiling import ProfileReport
from streamlit_pandas_profiling import st_profile_report

st.set_page_config(page_title="LOG Analyzer", layout="wide")

st.title("LOG Analyzer Dashboard")

ROWS = 500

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

def unauth_users():
    return pd.DataFrame({
        "ip_address": np.random.randint(1000000000, 9999999999, ROWS),
        "attempts": np.random.randint(1, 50, ROWS),
        "attack_type": np.random.choice(["BruteForce", "SQLInjection", "XSS"], ROWS),
        "blocked": np.random.choice([True, False], ROWS),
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

st.sidebar.header("Controls")

log_choice = st.sidebar.selectbox(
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
profile_on = st.sidebar.checkbox("Run Profiling")

if generate:
    if log_choice == "User Login Count":
        df = user_logins()
    elif log_choice == "Session Duration":
        df = session_duration()
    elif log_choice == "Unauth Access Attempts":
        df = unauth_users()
    elif log_choice == "DOS / Blank Requests":
        df = dos_requests()
    else:
        df = service_usage()
else:
    st.info("Click **Generate Logs** to create data")
    st.stop()

st.subheader(log_choice)
st.dataframe(df, use_container_width=True)

col1, col2, col3 = st.columns(3)
col1.metric("Total Rows", len(df))
col2.metric("Unique First Column", df.iloc[:, 0].nunique())
col3.metric("Columns", df.shape[1])

if profile_on:
    st.subheader("Pandas Profiling Report")
    profile = ProfileReport(df, explorative=True)
    st_profile_report(profile)
