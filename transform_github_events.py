
import json
import pandas as pd
from pathlib import Path

from logger_config import logger

BASE_DIR = Path(__file__).resolve().parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def transform_events():

    logger.info("Starting GitHub events transformation")

    json_files = sorted(RAW_DIR.glob("github_events_*.json"))

    if not json_files:
        logger.error("No raw JSON files found in %s", RAW_DIR)
        raise FileNotFoundError("No raw GitHub event files found")

    logger.info("Found %d raw JSON files", len(json_files))

    records = []

    try:
        for json_file in json_files:

            logger.info("Reading raw file: %s", json_file.name)

            with open(json_file, "r", encoding="utf-8") as file:
                events = json.load(file)

            if not isinstance(events, list):
                raise ValueError(
                    f"Expected a JSON list in {json_file.name}"
                )

            for event in events:

                if not isinstance(event, dict):
                    logger.warning(
                        "Skipping invalid event in %s",
                        json_file.name
                    )
                    continue

                records.append({
                    "event_id": event.get("id"),
                    "event_type": event.get("type"),
                    "username": (event.get("actor") or {}).get("login"),
                    "repository": (event.get("repo") or {}).get("name"),
                    "event_timestamp": event.get("created_at"),
                    "is_public": event.get("public")
                })

        df = pd.DataFrame(records)

        initial_count = len(df)

        logger.info("Total raw records collected: %d", initial_count)

        df = df.dropna(subset=["event_id", "event_type"])

        df = df.drop_duplicates(subset=["event_id"])

        df["event_timestamp"] = pd.to_datetime(
            df["event_timestamp"],
            utc=True,
            errors="coerce"
        )

        df = df.dropna(subset=["event_timestamp"])

        removed_count = initial_count - len(df)

        output_file = PROCESSED_DIR / "github_events_cleaned.csv"

        df.to_csv(output_file, index=False)

        logger.info("Transformation completed successfully")
        logger.info("Unique clean records: %d", len(df))
        logger.info("Invalid/duplicate records removed: %d", removed_count)
        logger.info("Processed CSV saved: %s", output_file)

        return output_file

    except (OSError, ValueError, json.JSONDecodeError):
        logger.exception("GitHub data transformation failed")
        raise

    except Exception:
        logger.exception("Unexpected transformation error")
        raise


if __name__ == "__main__":
    transform_events()
