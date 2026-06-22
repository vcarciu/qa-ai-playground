from pages.checkbox_page import CheckboxPage
from playwright.sync_api import Page, expect

def test_checkbox_operations_with_pom(page: Page):
    # 1. Inițializăm obiectul paginii noastre.
    # 'page' este browserul oferit automat de pytest-playwright.
    checkbox_page = CheckboxPage(page)
    
    # 2. Deschidem pagina
    checkbox_page.open()
    
    # 3. Verificăm starea inițială:
    # Prima căsuță ar trebui să fie NEBIFATĂ în mod implicit pe acest site
    expect(checkbox_page.first_checkbox).not_to_be_checked()
    assert checkbox_page.is_first_checked() is False
    
    # A doua căsuță ar trebui să fie BIFATĂ în mod implicit
    expect(checkbox_page.second_checkbox).to_be_checked()
    
    # 4. Facem acțiuni folosind metodele din clasa noastră
    checkbox_page.check_first()
    checkbox_page.uncheck_second()
    
    # 5. Verificăm rezultatul final (Assertion)
    expect(checkbox_page.first_checkbox).to_be_checked()
    assert checkbox_page.is_first_checked() is True
    expect(checkbox_page.second_checkbox).not_to_be_checked()
