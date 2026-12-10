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

    def poczekaj_na_zaladowanie(self):
        self.tytul_strony.wait_for()
        

    def przejdz_dalej(self):
        self.przycisk_kontynuuj.click()
        overview = OverviewPage(self.page)
        overview.poczekaj_na_zaladowanie()
        return overview

    def wypelnij_checkout_poprawnie(self, imie, nazwisko, kod_pocztowy):
        self.imie.fill(imie)
        self.nazwisko.fill(nazwisko)
        self.kod_pocztowy.fill(kod_pocztowy)
        self.przejdz_dalej
