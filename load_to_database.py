
import sqlite3
import pandas as pd
from pathlib import Path

from logger_config import logger

BASE_DIR = Path(__file__).resolve().parent

CSV_FILE = BASE_DIR / "data" / "processed" / "github_events_cleaned.csv"
DB_FILE = BASE_DIR / "data" / "github_events.db"


def load_data():

    logger.info("Starting incremental database loading")

    if not CSV_FILE.exists():
        logger.error("Cleaned CSV file not found: %s", CSV_FILE)
        return

    try:
        df = pd.read_csv(CSV_FILE)
        logger.info("Loaded %d records from CSV", len(df))

        connection = sqlite3.connect(DB_FILE)

        try:
            cursor = connection.cursor()

            # Check existing table structure
            cursor.execute("PRAGMA table_info(github_events)")
            columns = cursor.fetchall()

            has_primary_key = any(
                column[1] == "event_id" and column[5] == 1
                for column in columns
            )

            # Migrate table if primary key is missing
            if not has_primary_key:

                logger.info("Migrating existing database table")

                cursor.execute("""
                    CREATE TABLE github_events_new (
                        event_id TEXT PRIMARY KEY,
                        event_type TEXT,
                        username TEXT,
                        repository TEXT,
                        event_timestamp TEXT,
                        is_public INTEGER
                    )
                """)

                if columns:
                    cursor.execute("""
                        INSERT OR IGNORE INTO github_events_new
                        SELECT event_id, event_type, username,
                               repository, event_timestamp, is_public
                        FROM github_events
                    """)

                    cursor.execute("DROP TABLE github_events")

                cursor.execute("""
                    ALTER TABLE github_events_new
                    RENAME TO github_events
                """)

                logger.info("Database table migration completed")

            else:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS github_events (
                        event_id TEXT PRIMARY KEY,
                        event_type TEXT,
                        username TEXT,
                        repository TEXT,
                        event_timestamp TEXT,
                        is_public INTEGER
                    )
                """)

            # Prepare records
            records = []

            for row in df.itertuples(index=False):
                records.append((
                    str(row.event_id),
                    row.event_type,
                    row.username,
                    row.repository,
                    row.event_timestamp,
                    int(row.is_public)
                ))

            logger.info("Prepared %d records for insertion", len(records))

            # Incremental insertion
            cursor.executemany("""
                INSERT OR IGNORE INTO github_events
                VALUES (?, ?, ?, ?, ?, ?)
            """, records)

            inserted = cursor.rowcount

            connection.commit()

            total = cursor.execute(
                "SELECT COUNT(*) FROM github_events"
            ).fetchone()[0]

            logger.info("Incremental loading completed")
            logger.info("New records inserted: %d", inserted)
            logger.info("Total database records: %d", total)

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    except Exception:
        logger.exception("Database loading failed")
        raise


if __name__ == "__main__":
    load_data()
