from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.lista_produktow = page.locator("[data-test='cart-list']")
        self.nazwa_produktu = page.locator("[data-test='cart-list'] [data-test='inventory-item-name']")
        self.przycisk_usun_plecak = page.locator("[data-test='remove-sauce-labs-backpack']")

    def poczekaj_na_zaladowanie(self):
        self.lista_produktow.wait_for()

    def usun_plecak(self):
        self.przycisk_usun_plecak.click()