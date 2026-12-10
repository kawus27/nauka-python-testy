from playwright.sync_api import Page
from pages.checkout_page import CheckoutPage
from pages.base_page import BasePage

class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.lista_produktow = page.locator("[data-test='cart-list']")
        self.nazwa_produktu = page.locator("[data-test='cart-list'] [data-test='inventory-item-name']")
        self.przycisk_usun_plecak = page.locator("[data-test='remove-sauce-labs-backpack']")
        self.przycisk_checkout = page.locator("[data-test=\"checkout\"]")

    def poczekaj_na_zaladowanie(self):
        self.lista_produktow.wait_for()

    def usun_plecak(self):
        self.przycisk_usun_plecak.click()

    def przejdz_do_checkout(self):
        self.przycisk_checkout.click()
        checkout = CheckoutPage(self.page)
        checkout.poczekaj_na_zaladowanie()
        return checkout