import logging
from datetime import datetime
import pytest
def setup_logger():
    logger = logging.getLogger("Techotlist_Logger")

    # Remove all existing handlers to avoid duplicate logs
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)

    # Set the log level
    logger.setLevel(logging.DEBUG)

    # Create a new file handler for writing logs to a file
    file_handler = logging.FileHandler("automation.log")
    file_handler.setLevel(logging.DEBUG)

    # Create a log formatter and add it to the handler
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    return logger

# Example usage
logger = setup_logger()

# Log some sample messages
logger.info("Test started.")
