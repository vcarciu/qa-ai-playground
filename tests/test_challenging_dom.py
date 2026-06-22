import pytest
from playwright.sync_api import Page, expect
import re

@pytest.fixture(scope="function", autouse=True)
def setup_teardown(page: Page):
    # Această funcție va rula înainte de fiecare test
    page.goto("https://the-internet.herokuapp.com/challenging_dom")
    yield
    # Putem adăuga screenshot aici dacă testul eșuează (opțional în viitor)

def test_click_blue_button(page: Page):
    """Testează butonul albastru folosind clasa CSS fixă."""
    # Butonul albastru este primul buton din container, are clasa 'button' simplă
    blue_button = page.locator(".button").first
    blue_button.click()
    # Verificăm că pagina s-a reîncărcat (URL-ul rămâne același pe acest site)
    expect(page.get_by_role("heading")).to_have_text("Challenging DOM")

def test_click_green_button(page: Page):
    """Testează butonul verde folosind clasa CSS 'success'."""
    green_button = page.locator(".button.success")
    green_button.click()
    expect(page.get_by_role("heading")).to_have_text("Challenging DOM")

def test_click_red_button(page: Page):
    """Testează butonul roșu folosind clasa CSS 'alert'."""
    red_button = page.locator(".button.alert")
    red_button.click()
    expect(page.get_by_role("heading")).to_have_text("Challenging DOM")

def test_edit_specific_row_dynamically(page: Page):
    """Găsește rândul nr 5, îi citește textul și apoi dă click pe edit."""
    # 1. Identificăm prima celulă din rândul nr 5 (index 4)
    # tr are index 0-9, să luăm rândul 5
    fifth_row_first_cell = page.locator("tbody tr").nth(4).locator("td").first
    row_text = fifth_row_first_cell.text_content()
    
    # 2. Folosim textul extras ca ancoră
    row = page.locator("tr").filter(has_text=row_text)
    row.get_by_role("link", name="edit").click()
    
    expect(page).to_have_url(re.compile(r".*#edit"))

def test_delete_specific_row_dynamically(page: Page):
    """Găsește ultimul rând din tabel și dă click pe delete."""
    # Luăm textul de pe ultimul rând (index 9)
    last_row_text = page.locator("tbody tr").last.locator("td").first.text_content()
    
    row = page.locator("tr").filter(has_text=last_row_text)
    row.get_by_role("link", name="delete").click()
    
    expect(page).to_have_url(re.compile(r".*#delete"))

def test_click_blue_button(page: Page):

    green_button = page.locator(".button.success")

    text = green_button.text_content()


    print(f"Pe butonul verde scrie acum: {text}")


def test_count_rows(page: Page):
    rows = page.locator("tbody tr")
    rows_number = rows.count()

    print(f"Am găsit {rows_number} rânduri.")

def test_count_columns(page: Page):
    # 1. Găsim primul rând (tr)
    first_row = page.locator("tbody tr").first
    # 2. În interiorul acelui rând, căutăm toate celulele (td)
    columns = first_row.locator("td")
     # 3. Numărăm câte td-uri sunt în acel rând specific
    columns_number = columns.count()
    print(f"Am găsit {columns_number} coloane.")

def test_verify_first_column_text(page: Page):
    rows = page.locator("tbody tr")
    count = rows.count()

    for i in range(count):
        cell = rows.nth(i).locator("td").first
        text = cell.text_content()
        assert "Iuvaret" in text
    print("Am terminat verificarea")

def test_verify_last_column_text(page: Page):
    rows = page.locator("tbody tr")
    count = rows.count()

    for i in range(count):
        cell = rows.nth(i).locator("td").nth(-2)
        text = cell.text_content()
        assert "Phaedrum" in text
    print("Am terminat verificarea")












