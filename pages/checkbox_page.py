from playwright.sync_api import Page

class CheckboxPage:
    def __init__(self, page: Page):
        # Salvăm obiectul de browser (page) în interiorul instanței noastre (self)
        self.page = page
        
        # Definim locatori expliciți pentru cele două checkbox-uri din pagină.
        # Astfel, testele nu trebuie să știe cum arată selectorii HTML.
        self.first_checkbox = page.locator("input[type='checkbox']").first
        self.second_checkbox = page.locator("input[type='checkbox']").nth(1)

    def open(self):
        """Navighează la pagina cu checkbox-uri"""
        self.page.goto("https://the-internet.herokuapp.com/checkboxes")

    def check_first(self):
        """Bifează prima căsuță"""
        self.first_checkbox.check()

    def uncheck_second(self):
        """Debifează a doua căsuță"""
        self.second_checkbox.uncheck()

    def is_first_checked(self):
        """Returnează True dacă prima căsuță este bifată, False altfel"""
        return self.first_checkbox.is_checked()
