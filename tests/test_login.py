from playwright.sync_api import Page, expect


def test_login_success(page: Page):
    page.goto("https://the-internet.herokuapp.com/login")

    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")

    page.click("button[type='submit']")

    flash_message = page.locator("#flash")

    expect(flash_message).to_contain_text(
        "You logged into a secure area!"
    )