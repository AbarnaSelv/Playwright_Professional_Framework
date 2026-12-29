
import pytest

from pages.personal_details_page import PersonalDetailsPage


@pytest.mark.personal_details
def test_save_personal_details(authenticated_page):
    personal_details_page = PersonalDetailsPage(authenticated_page)

    personal_details_page.open_personal_details()

    personal_details_page.select_gender("Female")

    personal_details_page.select_dob(
        month="November",
        year="2023",
        day="25"
    )

    personal_details_page.save_personal_details()
