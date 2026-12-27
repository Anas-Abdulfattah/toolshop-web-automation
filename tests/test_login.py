import pytest

from core.data_reader import read_csv

pytestmark = pytest.mark.regression


@pytest.mark.smoke
@pytest.mark.p1
def test_login_with_valid_user(login_page, account_page, header, customer):
    login_page.login(customer["email"], customer["password"])

    assert account_page.title() == "My account"
    assert header.user_name() == customer["name"]


@pytest.mark.p1
@pytest.mark.parametrize("login", read_csv("invalid_logins.csv"), ids=lambda login: login["case"])
def test_login_with_invalid_data_shows_error(login_page, login):
    login_page.login(login["email"], login["password"])

    assert login_page.error_message() == login["message"]


@pytest.mark.p2
def test_logout_shows_sign_in_link(logged_in_user, header):
    header.sign_out()

    assert header.sign_in_text() == "Sign in"
