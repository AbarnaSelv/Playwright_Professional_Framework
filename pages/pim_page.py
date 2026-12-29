
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils.logger import logger


class PIMPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

        # ==================================================
        # NAVIGATION LOCATORS
        # ==================================================

        self.pim_link = page.get_by_role(
            "link", name="PIM", exact=True
        )

        self.add_employee_tab = page.get_by_role(
            "link", name="Add Employee", exact=True
        )

        # ==================================================
        # EMPLOYEE LIST LOCATORS
        # ==================================================

        self.employee_list_heading = page.get_by_role(
            "heading", name="Employee Information"
        )

        self.employee_id_search_input = page.locator(
            "//label[normalize-space()='Employee Id']"
            "/ancestor::div[contains(@class,'oxd-input-group')]"
            "//input"
        )

        self.search_button = page.get_by_role(
            "button", name="Search", exact=True
        )

        self.reset_button = page.get_by_role(
            "button", name="Reset", exact=True
        )

        self.employee_table = page.locator(".oxd-table")

        self.employee_rows = page.locator(
            ".oxd-table-body .oxd-table-row"
        )

        # ==================================================
        # ADD EMPLOYEE FORM LOCATORS
        # ==================================================

        self.add_employee_heading = page.get_by_role(
            "heading", name="Add Employee"
        )

        self.first_name_input = page.get_by_placeholder(
            "First Name"
        )

        self.middle_name_input = page.get_by_placeholder(
            "Middle Name"
        )

        self.last_name_input = page.get_by_placeholder(
            "Last Name"
        )

        self.employee_id_input = page.locator(
            "//label[normalize-space()='Employee Id']"
            "/ancestor::div[contains(@class,'oxd-input-group')]"
            "//input"
        )

        self.save_button = page.get_by_role(
            "button", name="Save", exact=True
        )

        self.personal_details_heading = page.get_by_role(
            "heading", name="Personal Details"
        )

    # ======================================================
    # PIM NAVIGATION
    # ======================================================

    def open_pim(self):
        logger.info("Opening PIM module")
        self.click(self.pim_link)

        expect(
            self.employee_list_heading
        ).to_be_visible(timeout=15000)

        logger.info("PIM module opened successfully")

    # ======================================================
    # EMPLOYEE SEARCH BY ID
    # ======================================================

    def search_employee_by_id(self, employee_id: str):
        logger.info("Searching employee using Employee ID")

        self.fill(
            self.employee_id_search_input,
            employee_id
        )

        self.click(self.search_button)

        expect(
            self.employee_rows.first
        ).to_be_visible(timeout=15000)

    # ======================================================
    # GET FIRST EMPLOYEE ID FROM TABLE
    # ==================================================

    def get_first_employee_id(self) -> str:
        expect(
            self.employee_rows.first
        ).to_be_visible(timeout=15000)

        first_row = self.employee_rows.first

        employee_id = first_row.locator(
            ".oxd-table-cell"
        ).nth(1).inner_text().strip()

        return employee_id

    # ======================================================
    # RESET EMPLOYEE SEARCH
    # ======================================================

    def reset_search(self):
        self.click(self.reset_button)

        expect(
            self.employee_id_search_input
        ).to_have_value("")

    # ======================================================
    # OPEN ADD EMPLOYEE PAGE
    # ======================================================

    def open_add_employee(self):
        self.click(self.add_employee_tab)

        expect(
            self.add_employee_heading
        ).to_be_visible(timeout=15000)

    # ======================================================
    # ADD NEW EMPLOYEE
    # ======================================================

    def add_employee(
        self,
        first_name: str,
        middle_name: str,
        last_name: str
    ) -> str:
        logger.info("Adding new employee")

        self.fill(self.first_name_input, first_name)
        self.fill(self.middle_name_input, middle_name)
        self.fill(self.last_name_input, last_name)

        # Capture generated Employee ID before saving
        employee_id = self.employee_id_input.input_value()

        logger.info("Saving new employee")
        self.click(self.save_button)

        expect(
            self.personal_details_heading
        ).to_be_visible(timeout=15000)

        logger.info("Employee added successfully")

        return employee_id

    # ======================================================
    # VERIFY EMPLOYEE ID IN SEARCH RESULTS
    # ======================================================

    def verify_employee_id(self, employee_id: str):
        expect(
            self.employee_rows.first
        ).to_contain_text(employee_id)

        logger.info("Employee ID verification completed")
