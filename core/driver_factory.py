from selenium import webdriver

from config import settings


def create_chrome(headless):
    options = webdriver.ChromeOptions()
    options.add_argument(f"--window-size={settings.WINDOW_WIDTH},{settings.WINDOW_HEIGHT}")
    options.add_experimental_option("prefs", {"intl.accept_languages": "en-US"})
    if headless:
        options.add_argument("--headless=new")
    return webdriver.Chrome(options=options)


def create_firefox(headless):
    options = webdriver.FirefoxOptions()
    options.add_argument(f"--width={settings.WINDOW_WIDTH}")
    options.add_argument(f"--height={settings.WINDOW_HEIGHT}")
    options.set_preference("intl.accept_languages", "en-US")
    if headless:
        options.add_argument("-headless")
    return webdriver.Firefox(options=options)


BROWSERS = {"chrome": create_chrome, "firefox": create_firefox}


def create_driver(browser, headless):
    driver = BROWSERS[browser](headless)
    driver.set_page_load_timeout(settings.PAGE_LOAD_TIMEOUT)
    return driver
