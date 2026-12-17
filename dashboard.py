
import sqlite3
import pandas as pd
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="GitHub Events Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 GitHub Events Analytics Dashboard")
st.write("Analysis of GitHub public events using our ETL pipeline.")

# Connect to database
DB_PATH = "data/github_events.db"

@st.cache_data(ttl=60)
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(
        "SELECT * FROM github_events",
        conn
    )
    conn.close()
    return df

try:
    df = load_data()

    if df.empty:
        st.warning("No event data found. Run the ETL pipeline first.")
    else:
        df["created_at"] = pd.to_datetime(
            df["created_at"], errors="coerce", utc=True
        )

        # KPI metrics
        col1, col2, col3 = st.columns(3)

        col1.metric("Total Events", len(df))
        col2.metric("Unique Repositories", df["repo_name"].nunique())
        col3.metric("Unique Developers", df["actor_login"].nunique())

        st.divider()

        # Event type chart
        st.subheader("Event Type Distribution")
        event_counts = df["event_type"].value_counts()
        st.bar_chart(event_counts)

        # Top repositories
        st.subheader("Top 10 Active Repositories")
        repo_counts = df["repo_name"].value_counts().head(10)
        st.bar_chart(repo_counts)

        # Recent events
        st.subheader("Recent GitHub Events")
        st.dataframe(
            df.sort_values("created_at", ascending=False).head(20),
            use_container_width=True
        )

except Exception as error:
    st.error(f"Dashboard error: {error}")
    st.info("Check that the database exists and the table name is correct.")
