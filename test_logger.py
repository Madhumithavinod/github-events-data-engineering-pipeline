
from logger_config import logger

logger.info("GitHub Events Pipeline started")
logger.info("Raw data extraction successful")
logger.info("Data transformation successful")
logger.info("Database loading successful")
logger.warning("No new records found during incremental loading")
logger.info("GitHub Events Pipeline completed")
