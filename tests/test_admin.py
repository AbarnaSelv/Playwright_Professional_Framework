
import pytest

from pages.admin_page import AdminPage


@pytest.mark.admin
def test_admin_checkbox_selection(authenticated_page):

    admin_page = AdminPage(authenticated_page)

    admin_page.open_admin()
    admin_page.verify_checkbox_selection()


@pytest.mark.admin
def test_select_user_role(authenticated_page):

    admin_page = AdminPage(authenticated_page)

    admin_page.open_admin()
    admin_page.select_user_role("ESS")


@pytest.mark.admin
def test_select_status(authenticated_page):

    admin_page = AdminPage(authenticated_page)

    admin_page.open_admin()
    admin_page.select_status("Enabled")
