
import requests
import json
from pathlib import Path
from datetime import datetime, timezone

from logger_config import logger

API_URL = "https://api.github.com/events"

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)


def fetch_github_events():

    logger.info("Starting GitHub API extraction")

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "GitHub-Events-Data-Pipeline"
    }

    try:
        logger.info("Connecting to GitHub API")

        response = requests.get(
            API_URL,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        events = response.json()

        logger.info("Successfully fetched %d events", len(events))

        timestamp = datetime.now(timezone.utc).strftime(
            "%Y%m%d_%H%M%S"
        )

        file_path = RAW_DIR / f"github_events_{timestamp}.json"

        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(events, file, indent=4)

        logger.info("Raw JSON data saved: %s", file_path)
        logger.info("GitHub API extraction completed successfully")

        return file_path

    except requests.exceptions.RequestException:
        logger.exception("GitHub API request failed")
        raise

    except (ValueError, OSError):
        logger.exception("JSON processing or file storage failed")
        raise


if __name__ == "__main__":
    fetch_github_events()
