from playwright.sync_api import Page
from pages.overview_page import OverviewPage

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.tytul_strony = page.locator("[data-test=\"title\"]")
        self.checkout_info = page.locator(".checkout_info")
        self.przycisk_kontynuuj = page.locator("[data-test=\"continue\"]")
        self.imie = page.locator("[data-test=\"firstName\"]")
        self.nazwisko = page.locator("[data-test=\"lastName\"]")
        self.kod_pocztowy = page.locator("[data-test=\"postalCode\"]")
        self.error = page.locator("[data-test=\"error\"]")

    def poczekaj_na_zaladowanie(self):
        self.checkout_info.wait_for()
        

    def przejdz_dalej(self):
        self.przycisk_kontynuuj.click()
        overview = OverviewPage(self.page)
        overview.poczekaj_na_zaladowanie()
        return overview

    def kliknij_kontynuuj(self):
        self.przycisk_kontynuuj.click()

    def wypelnij_checkout(self, imie, nazwisko, kod_pocztowy):
        self.imie.fill(imie)
        self.nazwisko.fill(nazwisko)
        self.kod_pocztowy.fill(kod_pocztowy)
