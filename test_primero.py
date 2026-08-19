from playwright.sync_api import Page, expect
import re

def test_titulo_google (page: Page):
    page.goto("https://www.google.com/")
    expect(page).to_have_title("Google")

def test_buscador_google(page: Page):
    page.goto("https://www.google.com/")
    caja_busqueda = page.locator("[name='q']")
    expect(caja_busqueda).to_be_visible()

def test_login_saucedemo(page: Page):
    page.goto("https://www.saucedemo.com")
    page.locator("[data-test=\"username\"]").fill("standard_user")
    page.locator("[data-test=\"password\"]").fill("secret_sauce")
    page.locator("[data-test=\"password\"]").press("Enter")
    page.locator("[data-test=\"item-4-img-link\"]").click()
    expect(page.locator("[data-test=\"add-to-cart\"]")).to_be_visible()