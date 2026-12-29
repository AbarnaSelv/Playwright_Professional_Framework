
import os
import pytest
from pathlib import Path
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.config import BASE_URL, USERNAME, PASSWORD
from playwright.sync_api import sync_playwright
from utils.logger import logger


# Capture test execution result
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


#browser fixture
@pytest.fixture #When we don't specify a scope, Pytest uses scope="function" by default.
def page(request):
    with sync_playwright() as playwright:

        # Run browser in headless mode on GitHub Actions
        headless = (
            os.getenv("GITHUB_ACTIONS") == "true"
            or os.getenv("CI", "false").lower() == "true"
        )

        browser = playwright.chromium.launch(headless=headless)
        context = browser.new_context()
        page = context.new_page()
        #context.new_page() tells Playwright to create a new browser tab
        #Playwright creates a Page object representing that tab
        #The variable page stores a reference to that object

        yield page #Pause this fixture function and give the Page object to whoever requested it.

        # Take screenshot if test fails
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)
            page.screenshot(
                path=str(screenshot_dir / f"{request.node.name}.png"),
                full_page=True
            )

        context.close()
        browser.close()


@pytest.fixture(scope="function")
def authenticated_page(page):
    logger.info("Starting authenticated session")
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(USERNAME, PASSWORD)
    logger.info("Authenticated session setup completed")
    
    dashboard_page = DashboardPage(page)
    dashboard_page.verify_dashboard()

    logger.info("Authenticated session setup completed")

    return page
    return page
