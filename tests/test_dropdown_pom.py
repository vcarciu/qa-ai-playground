from pages.dropdown_page import DropdownPage
from playwright.sync_api import expect

def test_dropdown_selection(page):
    # 1. Inițializăm obiectul paginii
    dropdown_page = DropdownPage(page)
    
    # 2. Deschidem pagina
    dropdown_page.open()
    
    # 3. Facem acțiunea de selecție
    dropdown_page.select_option("Option 1")
    
    # 4. Verificăm (Assertion)
    # Verificăm dacă valoarea din dropdown este acum "Option 1"
    expect(dropdown_page.dropdown_list).to_have_value("1")
    
    # Verificăm și textul opțiunii selectate folosind noua metodă
    assert dropdown_page.get_selected_text() == "Option 1"
