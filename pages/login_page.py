from playwright.sync_api import Page

class LoginPage:
    """
    Aceasta este o CLASĂ (Blueprint). 
    Ea descrie ce ESTE și ce FACE pagina de login.
    """
    
    def __init__(self, page: Page):
        """
        CONSTRUCTORUL: 
        Primește 'page' (browserul) și definește atributele (componentele).
        """
        self.page = page  # Atribut: browserul propriu-zis
        
        # Atribute: Locatorii (Ce ARE pagina)
        self.username_field = page.locator("#username")
        self.password_field = page.locator("#password")
        self.submit_button = page.locator("button[type='submit']")
        self.error_message = page.locator("#flash")

    # METODE (Ce FACE pagina)
    def open(self):
        """Acțiune: Se duce la adresa paginii"""
        self.page.goto("https://the-internet.herokuapp.com/login")

    def fill_login_form(self, user, password):
        """Acțiune: Completează câmpurile, dar NU apasă submit încă"""
        self.username_field.fill(user)
        self.password_field.fill(password)

    def submit(self):
        """Acțiune: Apasă butonul de login"""
        self.submit_button.click()

    def login(self, user, password):
        """
        METODĂ DE TIP 'SHORTCUT' (OOP logic):
        Această metodă combină mai multe acțiuni. 
        În test vom scrie doar o linie: login_page.login("user", "pass")
        """
        self.fill_login_form(user, password)
        self.submit()
