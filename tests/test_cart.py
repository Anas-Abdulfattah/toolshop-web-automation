import pytest

pytestmark = pytest.mark.regression


@pytest.mark.smoke
@pytest.mark.p1
def test_add_product_to_cart(home_page, product_page, header, cart_page, products):
    home_page.open_product(products["pliers"])

    assert product_page.add_to_cart() == "Product added to shopping cart."
    assert header.cart_quantity() == 1

    header.open_cart()

    assert cart_page.product_names() == [products["pliers"]]


@pytest.mark.p2
def test_add_product_with_quantity(home_page, product_page, header, cart_page, products):
    home_page.open_product(products["pliers"])
    price = product_page.price()

    product_page.add_to_cart(quantity=3)
    header.open_cart()

    assert cart_page.quantity() == 3
    assert cart_page.total() == pytest.approx(price * 3)


@pytest.mark.smoke
@pytest.mark.p1
def test_cart_total_of_two_products(
    product_in_cart, home_page, product_page, header, cart_page, products
):
    home_page.open().open_product(products["hammer"])
    hammer_price = product_page.price()
    product_page.add_to_cart()
    header.open_cart()

    assert cart_page.product_names() == [product_in_cart["name"], products["hammer"]]
    assert cart_page.line_prices() == [product_in_cart["price"], hammer_price]
    assert cart_page.total() == pytest.approx(product_in_cart["price"] + hammer_price)


@pytest.mark.p1
def test_change_quantity_updates_total(product_in_cart, header, cart_page):
    header.open_cart()

    cart_page.change_quantity(4)

    assert cart_page.quantity() == 4
    assert cart_page.total() == pytest.approx(product_in_cart["price"] * 4)


@pytest.mark.p2
def test_remove_product_empties_cart(product_in_cart, header, cart_page):
    header.open_cart()

    cart_page.remove_product()

    assert cart_page.empty_message() == "The cart is empty. Nothing to display."
