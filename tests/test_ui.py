from playwright.sync_api import Page, expect
from pages.login_page import LoginPage, BASE_URL

def test_tytul_strony(page: Page):
    page.goto(BASE_URL)
    expect(page).to_have_title("Swag Labs")


def test_poprawne_logowanie(page: Page):
    login_page = LoginPage(page)
    login_page.otworz()
    login_page.zaloguj("standard_user", "secret_sauce")
    expect(page).to_have_url(f"{BASE_URL}/inventory.html")

def test_zle_haslo(page: Page):
    login_page = LoginPage(page)
    login_page.otworz()
    login_page.zaloguj("standard_user", "zlehaslo")
    expect(login_page.komunikat_bledu).to_contain_text("Username and password do not match")

def test_zablokowany_uzytkownik(page: Page):
    login_page = LoginPage(page)
    login_page.otworz()
    login_page.zaloguj("locked_out_user", "secret_sauce")
    expect(login_page.komunikat_bledu).to_contain_text("this user has been locked out")


def test_dodanie_do_koszyka(strona_produktow):
    expect(strona_produktow.tytul_strony).to_have_text("Products")
    strona_produktow.dodaj_plecak_do_koszyka()
    expect(strona_produktow.koszyk_licznik).to_have_text("1")

def test_plecak_w_koszyku(strona_produktow):
    strona_produktow.dodaj_plecak_do_koszyka()
    koszyk = strona_produktow.przejdz_do_koszyka()
    expect(koszyk.nazwa_produktu).to_have_text("Sauce Labs Backpack")    

def test_usuniecie_z_koszyka(strona_produktow):
    strona_produktow.dodaj_plecak_do_koszyka()
    strona_produktow.usun_plecak_z_koszyka()
    expect(strona_produktow.koszyk_licznik).to_be_hidden()

def test_usuniecie_plecaka_w_koszyku(strona_produktow):
    strona_produktow.dodaj_plecak_do_koszyka()
    koszyk = strona_produktow.przejdz_do_koszyka()
    expect(koszyk.nazwa_produktu).to_have_text("Sauce Labs Backpack")
    koszyk.usun_plecak()
    expect(koszyk.nazwa_produktu).to_be_hidden()

def test_pelny_checkout(strona_produktow):
    strona_produktow.dodaj_plecak_do_koszyka()
    koszyk = strona_produktow.przejdz_do_koszyka()
    checkout = koszyk.przejdz_do_checkout()
    expect(checkout.tytul_strony).to_have_text("Checkout: Your Information")
    checkout.wypelnij_checkout("User", "Testowy", "12345")
    overview = checkout.przejdz_dalej()
    expect(overview.header).to_have_text("Checkout: Overview")
    complete = overview.zakoncz()
    expect(complete.thanks).to_have_text("Thank you for your order!")

def test_checkout_bez_imienia(strona_produktow):
    strona_produktow.dodaj_plecak_do_koszyka()
    koszyk = strona_produktow.przejdz_do_koszyka()
    checkout = koszyk.przejdz_do_checkout()
    expect(checkout.tytul_strony).to_have_text("Checkout: Your Information")
    checkout.wypelnij_checkout("", "Testowy", "12345")
    checkout.kliknij_kontynuuj()
    expect(checkout.error).to_have_text("Error: First Name is required")