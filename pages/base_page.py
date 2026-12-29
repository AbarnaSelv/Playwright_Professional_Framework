from playwright.sync_api import Page, expect


class BasePage:

    def __init__(self, page: Page):
        self.page = page
        #self in Python refers to the current object of a class, 
        # allowing its methods to access and modify that object's attributes and other methods.

    def navigate(self, url: str):
        self.page.goto(url)

    def click(self, locator):
        locator.click()

    def fill(self, locator, value: str):
        locator.fill(value)

    def clear(self, locator):
        locator.clear()

    def get_text(self, locator):
        return locator.inner_text()

    def is_visible(self, locator):
        return locator.is_visible()

    def is_enabled(self, locator):
        return locator.is_enabled()

    def press(self, locator, key: str):
        locator.press(key)

    def select_option(self, locator, value: str):
        locator.select_option(value)

    def verify_visible(self, locator):
        expect(locator).to_be_visible()
    
    def verify_text(self, locator, expected_text: str):
        expect(locator).to_have_text(expected_text)
       
        
    