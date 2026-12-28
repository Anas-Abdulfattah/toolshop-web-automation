import pytest
from pytest_html import extras
from pytest_metadata.plugin import metadata_key

from config import settings
from core.data_reader import read_json
from core.driver_factory import BROWSERS, create_driver
from core.logger import get_logger
from core.screenshot import take_screenshot
from pages.account_page import AccountPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.header import Header
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


def pytest_addoption(parser):
    parser.addoption("--browser", choices=list(BROWSERS), default="chrome")
    parser.addoption("--headless", action="store_true")
    parser.addoption("--env", choices=list(settings.BASE_URLS), default="live")


def pytest_configure(config):
    config.stash[metadata_key]["Browser"] = config.getoption("--browser")
    config.stash[metadata_key]["Shop"] = settings.BASE_URLS[config.getoption("--env")]


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    driver = getattr(item, "driver", None)
    if report.failed and driver:
        screenshot = take_screenshot(driver, item.name)
        report.extras = [extras.png(screenshot)] if screenshot else []
    return report


@pytest.fixture
def base_url(request):
    return settings.BASE_URLS[request.config.getoption("--env")]


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    get_logger().info("START %s on %s", request.node.name, browser)
    driver = create_driver(browser, request.config.getoption("--headless"))
    request.node.driver = driver
    yield driver
    request.node.driver = None
    driver.quit()
    get_logger().info("END %s", request.node.name)


@pytest.fixture
def header(driver, base_url):
    return Header(driver, base_url)


@pytest.fixture
def login_page(driver, base_url):
    return LoginPage(driver, base_url).open()


@pytest.fixture
def account_page(driver, base_url):
    return AccountPage(driver, base_url)


@pytest.fixture
def home_page(driver, base_url):
    return HomePage(driver, base_url).open()


@pytest.fixture
def product_page(driver, base_url):
    return ProductPage(driver, base_url)


@pytest.fixture
def cart_page(driver, base_url):
    return CartPage(driver, base_url)


@pytest.fixture
def checkout_page(driver, base_url):
    return CheckoutPage(driver, base_url)


@pytest.fixture
def customer():
    return read_json("users.json")["customer"]


@pytest.fixture
def products():
    return read_json("products.json")


@pytest.fixture
def order():
    return read_json("checkout.json")


@pytest.fixture
def logged_in_user(login_page, header, customer):
    login_page.login(customer["email"], customer["password"])
    assert header.user_name() == customer["name"]
    return customer


@pytest.fixture
def product_in_cart(home_page, product_page, products):
    home_page.open_product(products["pliers"])
    price = product_page.price()
    product_page.add_to_cart()
    return {"name": products["pliers"], "price": price}
