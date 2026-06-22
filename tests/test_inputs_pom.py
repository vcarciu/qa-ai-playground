from pages.inputs_page import InputsPage
from playwright.sync_api import Page, expect

def test_inputs_operations_with_pom(page:Page):
    input_page = InputsPage(page)
    input_page.open()
    input_page.enter_number(12345)

    expect(input_page.inputs).to_have_value("12345")
