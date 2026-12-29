
from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from utils.logger import logger


class LoginPage(BasePage): #LoginPage inherits methods from BasePage.

    def __init__(self, page: Page):
        super().__init__(page) #Calls the parent class constructor so BasePage can store the Playwright Page object.

        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")

        self.invalid_credentials_message = page.get_by_text(
            "Invalid credentials",
            exact=True
        )

    # Login action
    def login(self, username: str, password: str):
        logger.info("Entering login credentials")
        self.fill(self.username_input, username)
        self.fill(self.password_input, password)

        logger.info("Clicking login button")
        self.click(self.login_button)

    # Verify invalid login
    def verify_invalid_login(self):
        logger.info("Verifying invalid login message")
        expect(self.invalid_credentials_message).to_be_visible()
        logger.info("Invalid login verification completed")
