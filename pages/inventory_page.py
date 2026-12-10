from playwright.sync_api import Page
from pages.base_page import BasePage

class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.przycisk_dodaj_plecak = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.przycisk_usun_plecak = page.locator("[data-test=\"remove-sauce-labs-backpack\"]")

    def dodaj_plecak_do_koszyka(self):
        self.przycisk_dodaj_plecak.click()

    def usun_plecak_z_koszyka(self):
        self.przycisk_usun_plecak.click()