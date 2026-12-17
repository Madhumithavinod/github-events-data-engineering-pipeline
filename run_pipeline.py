
from fetch_github_events import fetch_github_events
from transform_github_events import transform_events
from load_to_database import load_data
from logger_config import logger


def run_pipeline():

    logger.info("=" * 50)
    logger.info("GITHUB EVENTS ETL PIPELINE STARTED")
    logger.info("=" * 50)

    try:
        # Step 1: Extract
        logger.info("STEP 1: DATA EXTRACTION")
        fetch_github_events()

        # Step 2: Transform
        logger.info("STEP 2: DATA TRANSFORMATION")
        transform_events()

        # Step 3: Load
        logger.info("STEP 3: DATABASE LOADING")
        load_data()

        logger.info("=" * 50)
        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")
        logger.info("=" * 50)

    except Exception:
        logger.exception("ETL PIPELINE FAILED")
        raise


if __name__ == "__main__":
    run_pipeline()
