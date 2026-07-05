"""
utils/logger.py
================
Centralized logging system.
Console par colorful output aur logs/ folder mein file bhi save hoti hai.
"""

import logging
import os
from datetime import datetime
from colorama import Fore, Style, init

# colorama initialize karo (Windows ke liye zaruri hai)
init(autoreset=True)

LOG_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs")
os.makedirs(LOG_DIR, exist_ok=True)


class ColorFormatter(logging.Formatter):
    """Console logs ko colored banata hai."""

    COLORS = {
        logging.DEBUG:    Fore.CYAN,
        logging.INFO:     Fore.GREEN,
        logging.WARNING:  Fore.YELLOW,
        logging.ERROR:    Fore.RED,
        logging.CRITICAL: Fore.MAGENTA,
    }

    def format(self, record):
        color = self.COLORS.get(record.levelno, "")
        message = super().format(record)
        return f"{color}{message}{Style.RESET_ALL}"


def get_logger(name: str) -> logging.Logger:
    """
    Named logger banata hai jo:
    - Console par colored output deta hai
    - logs/YYYY-MM-DD.log file mein save karta hai

    Args:
        name: Logger ka naam (e.g. "Facebook", "OpenAI")

    Returns:
        logging.Logger instance
    """
    logger = logging.getLogger(name)

    if logger.handlers:
        return logger  # Already configured, dobara mat karo

    logger.setLevel(logging.DEBUG)

    fmt = "%(asctime)s | %(name)-15s | %(levelname)-8s | %(message)s"
    date_fmt = "%Y-%m-%d %H:%M:%S"

    # Console handler (colored)
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(ColorFormatter(fmt, datefmt=date_fmt))

    # File handler
    log_file = os.path.join(LOG_DIR, f"{datetime.now().strftime('%Y-%m-%d')}.log")
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(logging.Formatter(fmt, datefmt=date_fmt))

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger
