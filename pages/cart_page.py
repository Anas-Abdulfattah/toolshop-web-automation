from selenium.webdriver.common.by import By

from pages.base_page import BasePage, by_data_test


class CartPage(BasePage):
    PATH = "/checkout"

    PRODUCT_NAMES = by_data_test("product-title")
    QUANTITY = by_data_test("product-quantity")
    LINE_PRICES = by_data_test("line-price")
    TOTAL = by_data_test("cart-total")
    REMOVE = (By.CSS_SELECTOR, "app-cart .btn-danger")
    EMPTY_MESSAGE = (By.CSS_SELECTOR, "app-cart p")
    PROCEED = by_data_test("proceed-1")

    def product_names(self):
        return self.get_texts(self.PRODUCT_NAMES)

    def quantity(self):
        return int(self.get_value(self.QUANTITY))

    def line_prices(self):
        return self.get_prices(self.LINE_PRICES)

    def total(self):
        return self.get_price(self.TOTAL)

    def change_quantity(self, quantity):
        old_total = self.get_text(self.TOTAL)
        self.replace_number(self.QUANTITY, quantity)
        self.wait_text_changed(self.TOTAL, old_total)

    def remove_product(self):
        self.click(self.REMOVE)

    def empty_message(self):
        return self.get_text(self.EMPTY_MESSAGE)

    def proceed_to_checkout(self):
        self.click(self.PROCEED)
