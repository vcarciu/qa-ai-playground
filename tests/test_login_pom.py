from pages.login_page import LoginPage
from playwright.sync_api import expect

def test_login_successful_pom(page):
    """
    Acest test folosește obiectul LoginPage.
    Observă cum testul nu știe NIMIC despre selectori (ID-uri, CSS, etc.)
    """
    # 1. Inițializăm pagina (Aici se execută __init__ și se notează 'adresele')
    login_page = LoginPage(page)
    
    # 2. Navigăm (Abia acum browserul ajunge pe site)
    login_page.open()
    
    # 3. Completăm formularul
    # Playwright va folosi 'adresele' notate la pasul 1 pentru a găsi elementele acum
    login_page.fill_login_form("tomsmith", "SuperSecretPassword!")
    
    # 4. Trimitem formularul
    login_page.submit()
    
    # 5. Verificăm rezultatul
    expect(login_page.error_message).to_contain_text("You logged into a secure area!")

def test_login_failure_pom(page):
    """
    Test pentru login eșuat (parolă greșită).
    Observă cât de scurt este testul datorită metodei login() din clasă!
    """
    login_page = LoginPage(page)
    login_page.open()
    
    # Folosim metoda shortcut creată anterior
    login_page.login("utilizator_gresit", "parola_incorecta")
    
    # Verificăm că a apărut mesajul de eroare
    expect(login_page.error_message).to_contain_text("Your username is invalid!")
