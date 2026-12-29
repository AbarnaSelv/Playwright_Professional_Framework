
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils.logger import logger


class PersonalDetailsPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

        self.my_info_link = page.get_by_role(
            "link", name="My Info", exact=True
        )

        self.personal_details_heading = page.get_by_role(
            "heading", name="Personal Details"
        )

        self.male_radio = page.get_by_role(
            "radio", name="Male", exact=True
        )

        self.female_radio = page.get_by_role(
            "radio", name="Female", exact=True
        )

        self.dob_field = page.locator(
            "//label[normalize-space()='Date of Birth']"
            "/ancestor::div[contains(@class,'oxd-input-group')]"
            "//input"
        )

        self.dob_calendar_icon = self.dob_field.locator(
            "xpath=following-sibling::i"
        )

        self.save_button = page.locator(
            "(//button[@type='submit' and @class = "
            "'oxd-button oxd-button--medium oxd-button--secondary "
            "orangehrm-left-space'])[1]"
        )

    # Open Personal Details page
    def open_personal_details(self):
        logger.info("Opening Personal Details page")

        self.click(self.my_info_link)

        expect(self.personal_details_heading).to_be_visible(
            timeout=15000
        )

        logger.info("Personal Details page opened successfully")

    def select_dob(self, month: str, year: str, day: str):
        logger.info("Selecting Date of Birth")

        # Open the calendar
        self.click(self.dob_calendar_icon)

        # Locate the calendar popup
        calendar = self.page.locator(".oxd-date-input-calendar")

        # Select month
        month_selector = calendar.locator(".oxd-calendar-selector-month")
        month_selector.click()

        month_option = month_selector.locator(
            ".oxd-calendar-dropdown--option"
        ).filter(has_text=month)

        month_option.click()

        # Select year
        year_selector = calendar.locator(".oxd-calendar-selector-year")
        year_selector.click()

        year_option = year_selector.locator(
            ".oxd-calendar-dropdown--option"
        ).filter(has_text=year)

        year_option.click()

        # Select day
        date_option = calendar.locator(
            ".oxd-calendar-date"
        ).get_by_text(day, exact=True)

        date_option.click()

        # Verify selected date
        month_numbers = {
            "January": "01",
            "February": "02",
            "March": "03",
            "April": "04",
            "May": "05",
            "June": "06",
            "July": "07",
            "August": "08",
            "September": "09",
            "October": "10",
            "November": "11",
            "December": "12"
        }

        month_number = month_numbers[month]
        expected_date = f"{year}-{day}-{month_number}"

        expect(self.dob_field).to_have_value(expected_date)

        logger.info("Date of Birth selected successfully")

    def select_gender(self, gender: str):
        logger.info(f"Selecting gender: {gender}")

        form_loader = self.page.locator(".oxd-form-loader")
        expect(form_loader).to_be_hidden(timeout=15000)

        if gender == "Male":
            radio_button = self.male_radio

        elif gender == "Female":
            radio_button = self.female_radio

        else:
            raise ValueError(f"Invalid gender: {gender}")

        self.click(radio_button.locator(".."))

        expect(radio_button).to_be_checked()

        logger.info("Gender selected successfully")

    def save_personal_details(self):
        logger.info("Saving personal details")

        self.click(self.save_button)

        expect(
            self.page.get_by_text("Successfully Updated", exact=True)
        ).to_be_visible(timeout=15000)

        logger.info("Personal details saved successfully")
