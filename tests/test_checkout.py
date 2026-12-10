import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage, BASE_URL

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

@pytest.mark.parametrize("imie, nazwisko, kod, oczekiwany_blad", [
    pytest.param("", "Testowy", "12345", "Error: First Name is required", id="brak_imienia"),
    pytest.param("Jan", "", "12345", "Error: Last Name is required", id="brak_nazwiska"),
    pytest.param("Jan", "Testowy", "", "Error: Postal Code is required", id="brak_kodu"),
])

def test_checkout_brak_danych(strona_produktow, imie, nazwisko, kod, oczekiwany_blad):
    strona_produktow.dodaj_plecak_do_koszyka()
    koszyk = strona_produktow.przejdz_do_koszyka()
    checkout = koszyk.przejdz_do_checkout()
    expect(checkout.tytul_strony).to_have_text("Checkout: Your Information")
    checkout.wypelnij_checkout(imie, nazwisko, kod)
    checkout.kliknij_kontynuuj()
    expect(checkout.error).to_have_text(oczekiwany_blad)