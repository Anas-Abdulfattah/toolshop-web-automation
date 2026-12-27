from selenium.webdriver.common.by import By

from pages.base_page import BasePage, by_data_test


class LoginPage(BasePage):
    PATH = "/auth/login"

    EMAIL = by_data_test("email")
    PASSWORD = by_data_test("password")
    SUBMIT = by_data_test("login-submit")
    ERROR = (By.CSS_SELECTOR, "[data-test$='-error']")

    def login(self, email, password):
        self.type_text(self.EMAIL, email)
        self.type_text(self.PASSWORD, password, secret=True)
        self.click(self.SUBMIT)

    def error_message(self):
        return self.get_text(self.ERROR)
