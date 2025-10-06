import logging
import os
import sys
import time
from pathlib import Path
from logging.handlers import RotatingFileHandler

class CustomFormatter(logging.Formatter):
    """
    Custom formatter that formats logs as:
    <time> <level> <file:line> <message>
    """
    def format(self, record):
        # Get the original file name and line number
        file_name = Path(record.pathname).name
        line_number = record.lineno

        # Format the timestamp
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(record.created))

        # Format the log level (make it fixed width for better alignment)
        level = f"{record.levelname:<8}"

        # File location with line number
        location = f"{file_name}:{line_number}"

        # Construct the final message format
        return f"{timestamp} {level} {location:<25} {record.getMessage()}"

def setup_logger(name="socmed_analytics", log_level=logging.INFO):
    """
    Set up and configure a logger.

    Args:
        name: Name of the logger
        log_level: Logging level (default: INFO)

    Returns:
        The configured logger
    """
    logger = logging.getLogger(name)

    # Only set up the logger once
    if logger.handlers:
        return logger

    logger.setLevel(log_level)

    # Create formatters
    formatter = CustomFormatter()

    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Create file handler (optional)
    logs_dir = os.environ.get("LOGS_DIR", "logs")

    # Create logs directory if it doesn't exist
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)

    # Set up rotating file handler (max 10MB, keep 5 backup files)
    file_handler = RotatingFileHandler(
        f"{logs_dir}/{name}.log",
        maxBytes=10 * 1024 * 1024,
        backupCount=5
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    # Don't propagate to root logger
    logger.propagate = False

    return logger

# Create a default logger instance
logger = setup_logger()

def get_logger(name=None):
    """
    Get a logger with an optional custom name.

    Args:
        name: Optional name for the logger (default: None, uses the default logger)

    Returns:
        A configured logger instance
    """
    if name:
        return setup_logger(name)
    return logger
