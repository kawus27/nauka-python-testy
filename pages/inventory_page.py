from playwright.sync_api import Page
from pages.cart_page import CartPage

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.przycisk_dodaj_plecak = page.locator("[data-test='add-to-cart-sauce-labs-backpack']")
        self.koszyk_licznik = page.locator("[data-test='shopping-cart-badge']")
        self.tytul_strony = page.locator("[data-test='title']")
        self.ikona_koszyka = page.locator("[data-test='shopping-cart-link']")
        self.przycisk_usun_plecak = page.locator("[data-test=\"remove-sauce-labs-backpack\"]")

    def dodaj_plecak_do_koszyka(self):
        self.przycisk_dodaj_plecak.click()

    def usun_plecak_z_koszyka(self):
        self.przycisk_usun_plecak.click()

    def przejdz_do_koszyka(self):
        self.ikona_koszyka.click()
        koszyk = CartPage(self.page)
        koszyk.poczekaj_na_zaladowanie()
        return koszyk