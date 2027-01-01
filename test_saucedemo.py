from playwright.sync_api import Page, expect


def test_login_y_abrir_producto(page: Page):
    page.goto("https://www.saucedemo.com")
    page.locator("[data-test='username']").fill("standard_user")
    page.locator("[data-test='password']").fill("secret_sauce")
    page.locator("[data-test='login-button']").click()
    page.locator("[data-test='item-4-img-link']").click()
    expect(page.locator("[data-test='add-to-cart']")).to_be_visible()
