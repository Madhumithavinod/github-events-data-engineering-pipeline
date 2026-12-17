
import logging

from fetch_github_events import fetch_github_events
from transform_github_events import transform_events
from load_to_database import load_data


def run_pipeline():

    logging.info("Starting GitHub Events ETL Pipeline")

    try:
        # Step 1: Extract
        fetch_github_events()

        # Step 2: Transform
        transform_events()

        # Step 3: Load
        load_data()

        logging.info("ETL PIPELINE COMPLETED SUCCESSFULLY")

    except Exception as error:
        logging.exception(f"Pipeline failed: {error}")


if __name__ == "__main__":
    run_pipeline()
