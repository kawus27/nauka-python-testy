from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.tytul_strony = page.locator("[data-test='title']")