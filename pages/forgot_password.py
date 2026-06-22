from playwright.sync_api import Page

class ForgotPasswordPage:
    def __init__(self, page: Page):
        self.page = page
        # Locatorul pentru elementul select (harta paginii)
        self.forgot_password = page.locator("#email")
        self.form_submit = page.locator("text = Retrieve password")

    def open(self):
        self.page.goto("https://the-internet.herokuapp.com/forgot_password")

    def input_email(self, email):
        self.forgot_password.fill(email)

    def submit_email(self):
        self.form_submit.click()