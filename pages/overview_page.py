from playwright.sync_api import Page
from pages.complete_page import CompletePage
from pages.base_page import BasePage

class OverviewPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.header = page.locator("[data-test=\"secondary-header\"]")
        self.finish = page.locator("[data-test=\"finish\"]")

    def poczekaj_na_zaladowanie(self):
            self.finish.wait_for()
    
    def zakoncz(self):
        self.finish.click()
        complete = CompletePage(self.page)
        complete.poczekaj_na_zaladowanie()
        return complete
