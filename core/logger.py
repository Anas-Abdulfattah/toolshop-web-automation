import logging
import os

from config import settings


def get_logger():
    logger = logging.getLogger("toolshop")
    if logger.handlers:
        return logger

    settings.LOGS_DIR.mkdir(exist_ok=True)
    worker = os.getenv("PYTEST_XDIST_WORKER", "main")
    log_file = settings.LOGS_DIR / f"{worker}.log"

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    console_handler = logging.StreamHandler()
    file_handler = logging.FileHandler(log_file, mode="w", encoding="utf-8")

    for handler in (console_handler, file_handler):
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    logger.setLevel(logging.INFO)
    return logger
