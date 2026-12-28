import pytest

pytestmark = pytest.mark.regression


@pytest.mark.smoke
@pytest.mark.p1
def test_full_purchase(logged_in_user, product_in_cart, header, cart_page, checkout_page, order):
    header.open_cart()
    cart_page.proceed_to_checkout()
    checkout_page.proceed_to_address()
    checkout_page.fill_address(order["address"])
    checkout_page.proceed_to_payment()

    assert checkout_page.pay_with_card(order["card"]) == "Payment was successful"
    assert "Thanks for your order! Your invoice number is INV-" in checkout_page.confirm_order()
