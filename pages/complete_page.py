from playwright.sync_api import Page

class CompletePage:
    def __init__(self, page: Page):
        self.page = page
        self.thanks = page.locator("[data-test=\"complete-header\"]")

    def poczekaj_na_zaladowanie(self):
        self.thanks.wait_for()