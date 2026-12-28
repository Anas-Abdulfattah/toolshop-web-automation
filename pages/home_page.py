from selenium.webdriver.common.by import By

from pages.base_page import BasePage, by_data_test


class HomePage(BasePage):
    PATH = "/"

    PRODUCT_NAMES = by_data_test("product-name")
    PRODUCT_PRICES = by_data_test("product-price")
    SORT = by_data_test("sort")
    SORTING_COMPLETED = by_data_test("sorting_completed")
    SEARCH_QUERY = by_data_test("search-query")
    SEARCH_SUBMIT = by_data_test("search-submit")
    SEARCH_COMPLETED = by_data_test("search_completed")
    NO_RESULTS = by_data_test("no-results")
    NEXT_PAGE = by_data_test("pagination-next")

    def open(self):
        super().open()
        self.wait_visible(self.PRODUCT_NAMES)
        return self

    def product_names(self):
        return self.get_texts(self.PRODUCT_NAMES)

    def product_prices(self):
        return self.get_prices(self.PRODUCT_PRICES)

    def sort_by(self, option):
        self.select_option(self.SORT, option)
        self.wait_visible(self.SORTING_COMPLETED)

    def search(self, text):
        self.type_text(self.SEARCH_QUERY, text)
        self.click(self.SEARCH_SUBMIT)
        self.wait_visible(self.SEARCH_COMPLETED)

    def no_results_message(self):
        return self.get_text(self.NO_RESULTS)

    def go_to_next_page(self):
        first_name = self.get_text(self.PRODUCT_NAMES)
        self.click(self.NEXT_PAGE)
        self.wait_text_changed(self.PRODUCT_NAMES, first_name)

    def open_product(self, name):
        self.click((By.XPATH, f"//*[@data-test='product-name'][normalize-space()='{name}']"))
