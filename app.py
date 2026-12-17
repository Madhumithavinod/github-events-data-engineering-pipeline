
import sqlite3
import pandas as pd
import streamlit as st

from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="GitHub Events Dashboard",
    page_icon="📊",
    layout="wide"
)

# Database path
BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "data" / "github_events.db"

st.title("📊 GitHub Events Analytics Dashboard")
st.caption("Analysis of GitHub public events using our ETL pipeline.")

@st.cache_data
def load_data():
    with sqlite3.connect(DB_PATH) as connection:
        query = """
            SELECT
                event_id,
                event_type,
                username,
                repository,
                event_timestamp,
                is_public
            FROM github_events
        """
        return pd.read_sql_query(query, connection)

try:
    df = load_data()

    if df.empty:
        st.warning("No records found. Run the ETL pipeline first.")
        st.stop()

    df["event_timestamp"] = pd.to_datetime(
        df["event_timestamp"], errors="coerce", utc=True
    )

    # Key metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Events", len(df))
    col2.metric("Unique Users", df["username"].nunique())
    col3.metric("Repositories", df["repository"].nunique())
    col4.metric("Public Events", int(df["is_public"].sum()))

    st.divider()

    # Event type analysis
    st.subheader("Event Type Distribution")
    event_counts = df["event_type"].value_counts() 
    st.bar_chart(event_counts)

    # Top repositories
    left, right = st.columns(2)

    with left:
        st.subheader("Top 10 Repositories")
        repo_counts = df["repository"].value_counts().head(10)
        st.bar_chart(repo_counts)

    with right:
        st.subheader("Top 10 Active Users")
        user_counts = df["username"].value_counts().head(10)
        st.bar_chart(user_counts)

    # Timeline
    st.subheader("Events Over Time")
    timeline = (
        df.dropna(subset=["event_timestamp"])
        .set_index("event_timestamp")
        .resample("D")
        .size()
    )
    st.line_chart(timeline)

    # Raw data
    st.subheader("GitHub Events Data")
    st.dataframe(df, use_container_width=True)

    st.success("Dashboard loaded successfully!")

except Exception as error:
    st.error(f"Dashboard error: {error}")
