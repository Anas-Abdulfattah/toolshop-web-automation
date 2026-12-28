import base64
import re

from selenium.common.exceptions import WebDriverException
from urllib3.exceptions import HTTPError

from config import settings
from core.logger import get_logger


def take_screenshot(driver, test_name):
    file_name = re.sub(r"[^a-zA-Z0-9]+", "_", test_name).strip("_") + ".png"
    try:
        image = driver.get_screenshot_as_base64()
    except (WebDriverException, HTTPError):
        get_logger().error("FAILED %s, the browser could not take a screenshot", test_name)
        return None

    settings.SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    (settings.SCREENSHOTS_DIR / file_name).write_bytes(base64.b64decode(image))
    get_logger().error("FAILED %s, screenshot saved as %s", test_name, file_name)
    return image
