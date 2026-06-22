import pytest
from playwright.sync_api import Page, expect
import re

@pytest.fixture(scope="function", autouse=True)
def setup_teardown(page: Page):
    # Această funcție va rula înainte de fiecare test
    page.goto("https://the-internet.herokuapp.com/dropdown")
    yield
    # Putem adăuga screenshot aici dacă testul eșuează (opțional în viitor)


def test_select_option(page: Page):
    page.locator("#dropdown").select_option("2")
    expect( page.locator("#dropdown")).to_have_value("2")


def test_shadow_dom(page:Page):
    page.goto("https://the-internet.herokuapp.com/shadowdom")

    shadow = page.locator("span").first
    text = shadow.text_content()
    assert text == "Let's have some different text!"


def test_shadow_dom(page:Page):
    page.goto("https://the-internet.herokuapp.com/key_presses")
    page.locator("#target").click()
    page.keyboard.press("Backspace")

    text_locator = page.get_by_text("You entered: BACK_SPACE")

    expect(text_locator).to_be_visible()









