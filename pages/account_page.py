from pages.base_page import BasePage, by_data_test


class AccountPage(BasePage):
    PATH = "/account"

    TITLE = by_data_test("page-title")

    def title(self):
        return self.get_text(self.TITLE)
