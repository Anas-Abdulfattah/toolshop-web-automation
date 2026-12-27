from pages.base_page import BasePage, by_data_test


class Header(BasePage):
    SIGN_IN = by_data_test("nav-sign-in")
    USER_MENU = by_data_test("nav-menu")
    SIGN_OUT = by_data_test("nav-sign-out")

    def user_name(self):
        return self.get_text(self.USER_MENU)

    def sign_out(self):
        self.click(self.USER_MENU)
        self.click(self.SIGN_OUT)

    def sign_in_text(self):
        return self.get_text(self.SIGN_IN)
