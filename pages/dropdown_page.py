from playwright.sync_api import Page

class DropdownPage:
    def __init__(self, page: Page):
        self.page = page
        # Locatorul pentru elementul select (harta paginii)
        self.dropdown_list = page.locator("#dropdown") 

    def open(self):
        """Navighează la pagina cu dropdown"""
        self.page.goto("https://the-internet.herokuapp.com/dropdown")

    def select_option(self, option_text):
        """Selectează o opțiune după textul vizibil"""
        self.dropdown_list.select_option(label=option_text)

    def get_selected_text(self):
        """Returnează textul opțiunii care este selectată în acest moment"""
        return self.dropdown_list.locator("option:checked").inner_text()
