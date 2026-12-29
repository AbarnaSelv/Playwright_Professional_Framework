
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils.logger import logger


class AdminPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

        # Navigation
        self.admin_link = page.get_by_role("link", name="Admin")

        # Table
        self.username_column = page.get_by_role(
            "columnheader", name="Username"
        )

        self.table = page.locator(".oxd-table")

        self.header_checkbox = page.locator(
            ".oxd-table-header input[type='checkbox']"
        )

        self.row_checkboxes = page.locator(
            ".oxd-table-body input[type='checkbox']"
        )

        self.table_rows = page.locator(
            ".oxd-table-body .oxd-table-row"
        )

        # User Role dropdown
        self.user_role_dropdown = page.locator(
            "xpath=//label[normalize-space()='User Role']"
            "/ancestor::div[contains(@class,'oxd-input-group')]"
            "//div[contains(@class,'oxd-select-text') "
            "and contains(@class,'oxd-select-text--active')]"
        )

        # Status dropdown
        self.status_dropdown = page.locator(
            "xpath=//label[normalize-space()='Status']"
            "/ancestor::div[contains(@class,'oxd-input-group')]"
            "//div[contains(@class,'oxd-select-text') "
            "and contains(@class,'oxd-select-text--active')]"
        )

    def open_admin(self):
        logger.info("Opening Admin module")
        self.click(self.admin_link)
        expect(self.username_column).to_be_visible()
        logger.info("Admin module opened successfully")

    def select_user_role(self, role: str):
        logger.info(f"Selecting user role: {role}")
        self.click(self.user_role_dropdown)

        option = self.page.get_by_role(
            "option",
            name=role,
            exact=True
        )

        self.click(option)

        expect(self.user_role_dropdown).to_contain_text(role)
        logger.info(f"User role selected: {role}")

    def select_status(self, status: str):
        logger.info(f"Selecting status: {status}")
        self.click(self.status_dropdown)

        option = self.page.get_by_role(
            "option",
            name=status,
            exact=True
        )

        self.click(option)

        expect(self.status_dropdown).to_contain_text(status)
        logger.info(f"Status selected: {status}")

    def verify_checkbox_selection(self):
        logger.info("Verifying checkbox selection")

        expect(self.table).to_be_visible()

        # Select and deselect the first row checkbox
        first_checkbox = self.row_checkboxes.nth(0)

        self.click(first_checkbox.locator(".."))
        expect(first_checkbox).to_be_checked()

        self.click(first_checkbox.locator(".."))
        expect(first_checkbox).not_to_be_checked()

        # Select all
        self.click(self.header_checkbox.locator(".."))
        expect(self.header_checkbox).to_be_checked()

        # Verify Select All behavior
        for i in range(self.table_rows.count()):

            row = self.table_rows.nth(i)

            username = row.locator(
                ".oxd-table-cell"
            ).nth(1).inner_text().strip()

            checkbox = row.locator("input[type='checkbox']")

            if username == "Admin":
                expect(checkbox).not_to_be_checked()
            else:
                expect(checkbox).to_be_checked()

        # Deselect all
        self.click(self.header_checkbox.locator(".."))
        expect(self.header_checkbox).not_to_be_checked()

        for i in range(self.table_rows.count()):

            row = self.table_rows.nth(i)
            checkbox = row.locator("input[type='checkbox']")

            expect(checkbox).not_to_be_checked()

        logger.info("Checkbox selection verification completed")
