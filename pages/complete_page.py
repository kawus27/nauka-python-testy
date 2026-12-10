from playwright.sync_api import Page
from pages.base_page import BasePage

class CompletePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.thanks = page.locator("[data-test=\"complete-header\"]")

    def poczekaj_na_zaladowanie(self):
        self.thanks.wait_for()