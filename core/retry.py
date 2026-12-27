from functools import wraps

from selenium.common.exceptions import StaleElementReferenceException

from core.logger import get_logger

MAX_ATTEMPTS = 3


def retry_on_stale(action):
    @wraps(action)
    def wrapper(*args, **kwargs):
        for attempt in range(1, MAX_ATTEMPTS + 1):
            try:
                return action(*args, **kwargs)
            except StaleElementReferenceException:
                if attempt == MAX_ATTEMPTS:
                    raise
                get_logger().warning("Stale element in %s, attempt %s", action.__name__, attempt)

    return wrapper
