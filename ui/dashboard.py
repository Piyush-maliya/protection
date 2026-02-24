import streamlit as st
import time
import os

LOG_FILE = "logs/system.log"

st.set_page_config(
    page_title="ClawGuard-X ArmorIQ Dashboard",
    page_icon="🛡",
    layout="wide"
)

st.title("🛡 ClawGuard-X Autonomous Agent Dashboard")

st.markdown("Real-time Intent Enforcement and Agent Monitoring")


# Sidebar
st.sidebar.header("System Status")

if os.path.exists(LOG_FILE):
    st.sidebar.success("System Online")
else:
    st.sidebar.error("Log file not found")


# Metrics
col1, col2, col3 = st.columns(3)

total_actions = 0
blocked_actions = 0
executed_actions = 0

if os.path.exists(LOG_FILE):

    with open(LOG_FILE, "r") as f:
        logs = f.readlines()

    total_actions = len(logs)

    for log in logs:
        if "BLOCKED" in log:
            blocked_actions += 1
        if "EXECUTOR" in log:
            executed_actions += 1


col1.metric("Total Events", total_actions)
col2.metric("Executed Actions", executed_actions)
col3.metric("Blocked Actions", blocked_actions)


st.divider()


# Live log viewer
st.subheader("Live Agent Logs")

log_container = st.container()

def read_logs():

    if not os.path.exists(LOG_FILE):
        return ["No logs yet"]

    with open(LOG_FILE, "r") as f:
        return f.readlines()


logs = read_logs()

for log in reversed(logs[-20:]):

    if "BLOCKED" in log:

        st.error(log)

    elif "EXECUTOR" in log:

        st.success(log)

    elif "POLICY" in log:

        st.warning(log)

    else:

        st.info(log)


st.divider()


# File viewer
st.subheader("Sandbox File Viewer")

sandbox_path = "sandbox"

if os.path.exists(sandbox_path):

    files = os.listdir(sandbox_path)

    selected_file = st.selectbox("Select file", files)

    file_path = os.path.join(sandbox_path, selected_file)

    if os.path.exists(file_path):

        with open(file_path, "r") as f:
            content = f.read()

        st.text_area("File Content", content, height=200)


st.divider()


# Auto refresh
st.subheader("Auto Refresh")

if st.button("Refresh Logs"):
    st.rerun()


auto_refresh = st.checkbox("Enable Auto Refresh (5 sec)")

if auto_refresh:

    time.sleep(5)
    st.rerun()