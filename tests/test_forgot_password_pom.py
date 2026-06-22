from pages.forgot_password_page import ForgotPasswordPage
from playwright.sync_api import Page, expect

def test_forgot_password(page: Page):
    forgot_password = ForgotPasswordPage(page)
    
    forgot_password.open()
    forgot_password.input_email("test@example.com")
    forgot_password.submit_email()

    expect(page).to_have_url("https://the-internet.herokuapp.com/email_sent")
