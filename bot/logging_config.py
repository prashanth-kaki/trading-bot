import logging
import os
import sys

def setup_logging(log_filename="logs/trading.log"):
    """
    Configures application-wide logging.
    Logs to both a file and standard output (for unhandled errors).
    """
    log_dir = os.path.dirname(log_filename)
    if log_dir and not os.path.exists(log_dir):
        os.makedirs(log_dir)

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename),
        ]
    )

def get_logger(name):
    return logging.getLogger(name)
