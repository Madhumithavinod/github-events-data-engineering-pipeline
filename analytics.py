
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "data" / "github_events.db"

connection = sqlite3.connect(DB_FILE)

queries = {
    "1. Event Type Distribution": """
        SELECT event_type, COUNT(*) AS total_events
        FROM github_events
        GROUP BY event_type
        ORDER BY total_events DESC;
    """,

    "2. Most Active Users": """
        SELECT username, COUNT(*) AS total_events
        FROM github_events
        GROUP BY username
        ORDER BY total_events DESC
        LIMIT 10;
    """,

    "3. Most Active Repositories": """
        SELECT repository, COUNT(*) AS total_events
        FROM github_events
        GROUP BY repository
        ORDER BY total_events DESC
        LIMIT 10;
    """,

    "4. Public vs Non-Public Events": """
        SELECT is_public, COUNT(*) AS total_events
        FROM github_events
        GROUP BY is_public;
    """,

    "5. Rank Repositories": """
        SELECT
            repository,
            COUNT(*) AS total_events,
            RANK() OVER (
                ORDER BY COUNT(*) DESC
            ) AS activity_rank
        FROM github_events
        GROUP BY repository
        LIMIT 10;
    """
}

try:
    for title, query in queries.items():
        print("\n" + "=" * 55)
        print(title)
        print("=" * 55)

        cursor = connection.execute(query)

        for row in cursor.fetchall():
            print(row)

finally:
    connection.close()
