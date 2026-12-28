import pytest

from core.data_reader import read_csv, read_json

SORT_OPTIONS = read_json("sort_options.json")

pytestmark = pytest.mark.regression


@pytest.mark.smoke
@pytest.mark.p1
def test_product_list_shows_names_and_prices(home_page):
    names = home_page.product_names()
    prices = home_page.product_prices()

    assert len(names) == 9
    assert len(prices) == 9
    assert all(names)
    assert all(price > 0 for price in prices)


@pytest.mark.p3
def test_next_page_shows_other_products(home_page):
    first_page = home_page.product_names()

    home_page.go_to_next_page()

    assert set(home_page.product_names()).isdisjoint(first_page)


@pytest.mark.p2
@pytest.mark.parametrize("sort", SORT_OPTIONS["name"], ids=lambda sort: sort["option"])
def test_sort_products_by_name(home_page, sort):
    home_page.sort_by(sort["option"])

    names = home_page.product_names()
    assert names == sorted(names, key=str.lower, reverse=sort["descending"])


@pytest.mark.p2
@pytest.mark.parametrize("sort", SORT_OPTIONS["price"], ids=lambda sort: sort["option"])
def test_sort_products_by_price(home_page, sort):
    home_page.sort_by(sort["option"])

    prices = home_page.product_prices()
    assert prices == sorted(prices, reverse=sort["descending"])


@pytest.mark.p2
@pytest.mark.parametrize("search", read_csv("search_terms.csv"), ids=lambda search: search["term"])
def test_search_shows_only_matching_products(home_page, search):
    home_page.search(search["term"])

    assert all(search["term"] in name.lower() for name in home_page.product_names())


@pytest.mark.p3
def test_search_without_match_shows_message(home_page):
    home_page.search("no such product")

    assert home_page.no_results_message() == "There are no products found."


@pytest.mark.smoke
@pytest.mark.p1
def test_product_details_match_product_list(home_page, product_page):
    name = home_page.product_names()[0]
    price = home_page.product_prices()[0]

    home_page.open_product(name)

    assert product_page.name() == name
    assert product_page.price() == price
    assert product_page.description()


@pytest.mark.p2
def test_out_of_stock_product_cannot_be_added(home_page, product_page, products):
    home_page.open_product(products["out_of_stock"])

    assert product_page.out_of_stock_message() == "Out of stock"
    assert not product_page.can_be_added_to_cart()
