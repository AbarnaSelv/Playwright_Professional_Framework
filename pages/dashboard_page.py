from playwright.sync_api import Page
from pages.base_page import BasePage
from utils.logger import logger


class DashboardPage(BasePage):

    def __init__(self, page: Page):
        super().__init__(page)

        self.dashboard_heading = page.get_by_role(
            "heading", name="Dashboard"
        )

    def verify_dashboard(self):
        logger.info("Verifying dashboard visibility")
        self.verify_visible(self.dashboard_heading)
        logger.info("Dashboard verification completed")