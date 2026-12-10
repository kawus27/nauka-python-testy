from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.tytul_strony = page.locator("[data-test='title']")
        self.koszyk_licznik = page.locator("[data-test='shopping-cart-badge']")
        self.ikona_koszyka = page.locator("[data-test='shopping-cart-link']")

    def przejdz_do_koszyka(self):
        from pages.cart_page import CartPage
        self.ikona_koszyka.click()
        koszyk = CartPage(self.page)
        koszyk.poczekaj_na_zaladowanie()
        return koszyk