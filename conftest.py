import pytest

from config import settings
from core.driver_factory import BROWSERS, create_driver
from core.logger import get_logger


def pytest_addoption(parser):
    parser.addoption("--browser", choices=list(BROWSERS), default="chrome")
    parser.addoption("--headless", action="store_true")
    parser.addoption("--env", choices=list(settings.BASE_URLS), default="live")


@pytest.fixture
def base_url(request):
    return settings.BASE_URLS[request.config.getoption("--env")]


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    get_logger().info("START %s on %s", request.node.name, browser)
    driver = create_driver(browser, request.config.getoption("--headless"))
    yield driver
    driver.quit()
    get_logger().info("END %s", request.node.name)
