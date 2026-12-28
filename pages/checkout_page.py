from selenium.webdriver.common.by import By

from pages.base_page import BasePage, by_data_test


class CheckoutPage(BasePage):
    PATH = "/checkout"

    PROCEED_TO_ADDRESS = by_data_test("proceed-2")
    COUNTRY = by_data_test("country")
    POSTAL_CODE = by_data_test("postal_code")
    HOUSE_NUMBER = by_data_test("house_number")
    CITY = by_data_test("city")
    STATE = by_data_test("state")
    PROCEED_TO_PAYMENT = by_data_test("proceed-3")
    PAYMENT_METHOD = by_data_test("payment-method")
    CARD_NUMBER = by_data_test("credit_card_number")
    CARD_EXPIRY = by_data_test("expiration_date")
    CARD_CVV = by_data_test("cvv")
    CARD_HOLDER = by_data_test("card_holder_name")
    FINISH = by_data_test("finish")
    PAYMENT_MESSAGE = by_data_test("payment-success-message")
    CONFIRMATION = (By.ID, "order-confirmation")

    def proceed_to_address(self):
        self.click(self.PROCEED_TO_ADDRESS)

    def fill_address(self, address):
        self.wait_has_value(self.CITY)
        self.select_option(self.COUNTRY, address["country"])
        self.type_text(self.POSTAL_CODE, address["postal_code"])
        self.type_text(self.HOUSE_NUMBER, address["house_number"])
        self.wait_has_value(self.STATE)

    def proceed_to_payment(self):
        self.click(self.PROCEED_TO_PAYMENT)

    def pay_with_card(self, card):
        self.select_option(self.PAYMENT_METHOD, "credit-card")
        self.type_text(self.CARD_NUMBER, card["number"])
        self.type_text(self.CARD_EXPIRY, card["expiry"])
        self.type_text(self.CARD_CVV, card["cvv"], secret=True)
        self.type_text(self.CARD_HOLDER, card["holder"])
        self.click(self.FINISH)
        return self.get_text(self.PAYMENT_MESSAGE)

    def confirm_order(self):
        self.click(self.FINISH)
        return self.get_text(self.CONFIRMATION)
