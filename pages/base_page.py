from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import settings
from core.logger import get_logger
from core.retry import retry_on_stale


def by_data_test(name):
    return By.CSS_SELECTOR, f"[data-test='{name}']"


class BasePage:
    PATH = "/"

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.logger = get_logger()
        self.wait = WebDriverWait(
            driver,
            settings.EXPLICIT_WAIT,
            ignored_exceptions=[ElementClickInterceptedException],
        )

    def open(self):
        url = self.base_url + self.PATH
        self.logger.info("Open %s", url)
        self.driver.get(url)
        return self

    def wait_visible(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator), f"Not visible: {locator[1]}"
        )

    def wait_clickable(self, locator):
        return self.wait.until(
            EC.element_to_be_clickable(locator), f"Not clickable: {locator[1]}"
        )

    @retry_on_stale
    def click(self, locator):
        self.logger.info("Click %s", locator[1])
        self.wait.until(lambda _: self._try_click(locator), f"Could not click: {locator[1]}")

    def _try_click(self, locator):
        self.wait_clickable(locator).click()
        return True

    @retry_on_stale
    def type_text(self, locator, text, secret=False):
        self.logger.info("Type '%s' into %s", "***" if secret else text, locator[1])
        element = self.wait_clickable(locator)
        element.clear()
        element.send_keys(text)

    @retry_on_stale
    def get_text(self, locator):
        return self.wait_visible(locator).text.strip()
