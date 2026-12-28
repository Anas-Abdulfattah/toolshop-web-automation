from selenium.webdriver.common.by import By

from pages.base_page import BasePage, by_data_test


class ProductPage(BasePage):
    NAME = (By.CSS_SELECTOR, "h1[data-test='product-name']")
    PRICE = by_data_test("unit-price")
    DESCRIPTION = by_data_test("product-description")
    OUT_OF_STOCK = by_data_test("out-of-stock")
    ADD_TO_CART = by_data_test("add-to-cart")

    def name(self):
        return self.get_text(self.NAME)

    def price(self):
        return self.get_price(self.PRICE)

    def description(self):
        return self.get_text(self.DESCRIPTION)

    def out_of_stock_message(self):
        return self.get_text(self.OUT_OF_STOCK)

    def can_be_added_to_cart(self):
        return self.wait_visible(self.ADD_TO_CART).is_enabled()
