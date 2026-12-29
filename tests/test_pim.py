
import pytest

from pages.pim_page import PIMPage
from utils.test_data_reader import load_test_data


@pytest.mark.pim
def test_search_and_reset_employee(authenticated_page):
    pim_page = PIMPage(authenticated_page)

    pim_page.open_pim()

    employee_id = pim_page.get_first_employee_id()
    print(f"Employee selected for search: {employee_id}")

    pim_page.search_employee_by_id(employee_id)
    pim_page.verify_employee_id(employee_id)
    pim_page.reset_search()


@pytest.mark.pim
def test_add_and_search_employee(authenticated_page):
    pim_page = PIMPage(authenticated_page)

    test_data = load_test_data()
    employee = test_data["employee"]

    pim_page.open_pim()
    pim_page.open_add_employee()

    employee_id = pim_page.add_employee(
        first_name=employee["first_name"],
        middle_name=employee["middle_name"],
        last_name=employee["last_name"]
    )

    print("Created Employee ID:", employee_id)

    assert employee_id

    pim_page.open_pim()
    pim_page.search_employee_by_id(employee_id)
    pim_page.verify_employee_id(employee_id)
