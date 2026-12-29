import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.config import BASE_URL
from utils.test_data_reader import load_test_data


@pytest.mark.login
def test_valid_login(page):
    login_page = LoginPage(page)

    login_page.navigate(BASE_URL)
    login_page.login("Admin", "admin123")

    dashboard_page = DashboardPage(page)
    dashboard_page.verify_dashboard()


@pytest.mark.login
@pytest.mark.parametrize(
    "credentials",
    load_test_data()["invalid_login"],
    ids=[
        "Invalid username and password",
        "Valid username and invalid password",
        "Invalid username and valid password"
    ]
)
def test_invalid_login_scenarios(page, credentials):
    login_page = LoginPage(page)

    login_page.navigate(BASE_URL)

    login_page.login(
        credentials["username"],
        credentials["password"]
    )

    login_page.verify_invalid_login()