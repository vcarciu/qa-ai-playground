from playwright.sync_api import Page

class InputsPage:
    def __init__(self, page: Page):
        self.page = page
        # Toate elementele paginii se definesc în constructor
        self.inputs = page.locator("input[type='number']")

    def open(self):
        """Deschide pagina de inputs"""
        self.page.goto("https://the-internet.herokuapp.com/inputs")
        
    def enter_number(self, number):
        """Introduce un număr în câmpul de text"""
        self.inputs.fill(str(number))
