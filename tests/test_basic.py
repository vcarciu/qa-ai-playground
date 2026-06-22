import time
from playwright.sync_api import sync_playwright

from playwright.sync_api import expect

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        yield page
        browser.close()


def add_elements(page, number):
    for i in range(number):
        page.locator("text=Add Element").click()




def test_title(page):
    page.goto("https://the-internet.herokuapp.com/login")
    expect(page).to_have_title("The Internet")

def test_enable_disable(page):
    page.goto("https://the-internet.herokuapp.com/dynamic_controls")
    input_field = page.locator("input[type='text']")
    expect(input_field).to_be_disabled()
    page.get_by_role("button", name="Enable").click()
    expect(input_field).to_be_enabled()



def get_flash_text(page):
    flash = page.locator("#flash")
    return flash.text_content()

def open_add_remove_page(browser):
    page = browser.new_page()
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    return page

def login(page, username, password):
    page.goto("https://the-internet.herokuapp.com/login")

    page.locator("#username").fill(username)
    page.locator("#password").fill(password)

    page.locator("button[type='submit']").click()

def old_test_add_element(browser):
    page = open_add_remove_page(browser)

    page.locator("text=Add Element").click()

    assert page.locator("text=Delete").is_visible()

    time.sleep(2)


def old_test_delete_element(browser):
    page = open_add_remove_page(browser)

    page.locator("text=Add Element").click()
    page.locator("text=Delete").click()
    assert page.locator("text=Delete").count() == 0

    time.sleep(2)


def test_login_success(page):
    login(page, "tomsmith", "SuperSecretPassword!")

    page.wait_for_selector("#flash")

    text = get_flash_text(page)

    assert is_login_success(text)

    flash = page.locator("#flash")
    assert flash.is_visible()


def test_login_fail(page):
    login(page, "tomsmith", "wrongpassword")

    flash = page.locator("#flash")

    expect(flash).to_contain_text("Your password is invalid!")

def test_checkbox(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox = page.locator("input[type='checkbox']").first
    expect(checkbox).not_to_be_checked()
    checkbox.click()
    expect(checkbox).to_be_checked()

    second_checkbox = page.locator("input[type='checkbox']").nth(1)
    expect(second_checkbox).to_be_checked()
    second_checkbox.click()
    expect(second_checkbox).not_to_be_checked()

def test_dropdown(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("1")

    expect(dropdown).to_have_value("1")

    selected_option = dropdown.locator("option:checked")

    expect(selected_option).to_have_text("Option 1")

def test_input(page):
    page.goto("https://the-internet.herokuapp.com/inputs")
    input_field = page.locator("input")
    input_field.fill("123")
    expect(input_field).to_have_value("123")

def test_wait_for_text(page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")
    page.locator("text=Start").click()
    hello_text = page.locator("#finish")
    expect(hello_text).to_have_text("Hello World!")

def test_loading(page):
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/1")

    page.locator("text=Start").click()

    finish = page.locator("#finish")

    expect(finish).to_have_text("Hello World!")

def test_delete_buttons(page):
    go_to_add_remove_elements_page(page)


    add_elements(page, 5)



    delete_button = page.locator("text=Delete")

    delete_button.nth(2).click()

    assert delete_button.count() == 4

def test_multiple_list(page):
    go_to_add_remove_elements_page(page)
    delete_buttons = page.locator("text=Delete")
    for i in range(3):
        page.locator("text=Add Element").click()
        expect(delete_buttons.nth(i)).to_be_visible()




def test_lists(page):
    page.goto("https://the-internet.herokuapp.com/challenging_dom")
    table = page.locator("table")
    expect(table).to_contain_text("Iuvaret0")

    rows = page.locator("tbody tr")

    expect(rows.first).to_contain_text("Iuvaret0")
    rows.first.locator("text=edit").click()
    first_cell = rows.first.locator("td")
    expect(first_cell.first).to_contain_text("Iuvaret0")

def test_link_assert(page):
    login(page, "tomsmith", "SuperSecretPassword!")
    expect(page).to_have_url("https://the-internet.herokuapp.com/secure")





def old_test_login_fail_username(browser):
    page = browser.new_page()

    login(page, "lala", "SuperSecretPassword!")

    page.wait_for_selector("#flash")

    text = get_flash_text(page)

    print("FAIL TEST")
    print(text)

    if "Your username is invalid!" in text:
        print("✅ TEST PASSED")
    else:
        print("❌ TEST FAILED")




    time.sleep(3)
    page.close()

def test_first_checkbox_can_be_checked(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    first = checkboxes.nth(0)

    expect(first).not_to_be_checked()
    first.check()
    expect(first).to_be_checked()

def test_second_checkbox_can_be_unchecked(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    second = checkboxes.nth(1)
    expect(second).to_be_checked()
    second.uncheck()
    expect(second).not_to_be_checked()

def test_user_can_select_option_2(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")
    dropdown = page.locator("#dropdown")

    dropdown.select_option("2")

    expect(dropdown).to_have_value("2")

def test_user_sees_success_message_after_login(page):
    login(page, "tomsmith", "SuperSecretPassword!")
    assert is_login_success("You logged into a secure area!") == True
    assert "/secure" in page.url

def test_add_remove_elements_creates_three_delete_buttons(page):
    go_to_add_remove_elements_page(page)
    add_elements(page,3)
    delete_buttons = page.locator("text=Delete")
    assert delete_buttons.count() == 3
    delete_buttons.nth(0).click()
    assert delete_buttons.count() == 2

def test_user_can_see_all_delete_buttons_text(page):
    go_to_add_remove_elements_page(page)
    add_elements(page, 3)
    delete_buttons = page.locator("text=Delete")
    texts = delete_buttons.all_text_contents()
    for i in texts:
        assert i == "Delete"

def test_user_is_redirected_to_secure_page_after_login(page):
    login(page, "tomsmith", "SuperSecretPassword!")

    assert "/secure" in page.url
    logout = page.locator("text=Logout")
    expect(logout).to_have_text("Logout")

def is_login_success(text):
        if "You logged into a secure area!" in text:
            return True
        else:
            return False


def is_login_fail(text):
    if "Your password is invalid!" in text:
        return True
    else:
        return False





def test_add_element_pytest(page):
    go_to_add_remove_elements_page(page)
    page.locator("text=Add Element").click()

    assert page.locator("text=Delete").is_visible()

def test_input(page):
    page.goto("https://the-internet.herokuapp.com/inputs")
    input_field = page.get_by_role("spinbutton")
    input_field.fill("123")
    expect(input_field).to_have_value("123")
    input_field.fill("999")
    expect(input_field).to_have_value("999")

def test_input(page):
    page.goto("https://the-internet.herokuapp.com/inputs")
    input_field = page.get_by_role("spinbutton")
    assert input_field.get_attribute("placeholder") is None

def test_text_login_fail(page):
    test_login_fail(page)
    text = get_flash_text(page)
    if is_login_fail(text) is True:
        print(text)


def test_element_not_visible(page):
    go_to_add_remove_elements_page(page)
    add_elements(page,1)
    delete_button = page.locator("text=Delete")
    delete_button.click()
    expect(delete_button).not_to_be_visible()

def is_delete_button_visible(page):
    go_to_add_remove_elements_page(page)
    delete_button = page.locator("text=Delete")
    if delete_button.count() == 0:
        return False
    else:
        return True

def test_delete_buttons_text(page):
    go_to_add_remove_elements_page(page)
    add_elements(page, 3)
    delete_buttons = page.locator("text=Delete")
    for i in range(delete_buttons.count()):
        print(delete_buttons.nth(i).text_content())


def test_delete_buttons_have_correct_text(page):
    go_to_add_remove_elements_page(page)
    add_elements(page, 3)
    delete_buttons = page.locator("text=Delete")
    for i in range(delete_buttons.count()):
        expect(delete_buttons.nth(i)).to_have_text("Delete")

def test_current_url_after_login(page):
    login(page, "tomsmith", "SuperSecretPassword!")
    page_url = page.url
    print(page_url)
    assert "secure" in page_url

def test_logout(page):
    login(page, "tomsmith", "SuperSecretPassword!")
    logout_locator = page.get_by_role("link", name="Logout")
    logout_locator.click()
    page_url = page.url
    assert "secure" not in page_url
    expect(page.get_by_role("button", name="Login")).to_be_visible()


def test_checkbox_toggle(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    expect(checkboxes.nth(0)).not_to_be_checked()
    checkboxes.nth(0).click()
    expect(checkboxes.nth(0)).to_be_checked()
    checkboxes.nth(0).click()
    expect(checkboxes.nth(0)).not_to_be_checked()

def test_all_checkboxes_checked(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    counter = checkboxes.count()
    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            pass
        else:
            checkboxes.nth(i).click()
    for i in range(counter):
        expect(checkboxes.nth(i)).to_be_checked()

def test_checked_checkboxes_count(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    counter = checkboxes.count()
    j=0
    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            j=j+1
    print(j)
    assert j == 1

def test_collect_checkbox_states(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    counter = checkboxes.count()
    checkbox_states=[]
    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            checkbox_states.append("checked")
        else:
            checkbox_states.append("unchecked")
    print(checkbox_states)

def test_checkbox_states_match_expected(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    counter = checkboxes.count()
    checkbox_states=[]
    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            checkbox_states.append("checked")
        else:
            checkbox_states.append("unchecked")
    expected_states = ["unchecked" , "checked"]
    assert expected_states == checkbox_states


def go_to_add_remove_elements_page(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")


def test_delete_buttons_count_after_removal(page):
    go_to_add_remove_elements_page(page)

    add_elements(page, 5)

    delete_buttons = page.locator("#elements button")
    expect(delete_buttons).to_have_count(5)

    delete_buttons.nth(2).click()
    expect(delete_buttons).to_have_count(4)

    for i in range(delete_buttons.count()):
        expect(delete_buttons.nth(i)).to_have_text("Delete")


def test_only_one_checkbox_changes(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    checkboxes = page.locator("input[type='checkbox']")
    initial_states = [cb.is_checked() for cb in checkboxes.all()]

    checkboxes.nth(0).click()

    if initial_states[0]:
        expect(checkboxes.nth(0)).not_to_be_checked()
    else:
        expect(checkboxes.nth(0)).to_be_checked()

    new_states = [cb.is_checked() for cb in checkboxes.all()]

    assert initial_states[1:] == new_states[1:]


def test_delete_all_buttons(page):
    go_to_add_remove_elements_page(page)

    add_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    while delete_buttons.count() > 0:
        delete_buttons.nth(0).click()
    expect(delete_buttons).to_have_count(0)

def test_toggle_all_checkboxes(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")

    checkboxes = page.locator("input[type='checkbox']")
    initial_states = [cb.is_checked() for cb in checkboxes.all()]

    for i in range(checkboxes.count()):
        checkboxes.nth(i).click()

    new_states = [cb.is_checked() for cb in checkboxes.all()]

    for i in range(len(initial_states)):
        assert initial_states[i] != new_states[i]

def test_only_even_delete_buttons_removed(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page, 6)
    delete_buttons = page.locator("#elements button")

    for i in range(delete_buttons.count() - 1, -1, -1):
        if i % 2 == 0:
            delete_buttons.nth(i).click()


def test_delete_buttons_count_decreases(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    initial_count = delete_buttons.count()
    delete_buttons.nth(1).click()
    new_count = delete_buttons.count()

    assert  initial_count == new_count+1

def test_delete_button_text_remains_same(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page, 4)
    delete_buttons = page.locator("#elements button")
    lista_elemente = []
    for i in range(delete_buttons.count()):
        lista_elemente.append(delete_buttons.nth(i).text_content())
    print(lista_elemente)
    delete_buttons.nth(1).click()
    new_list = []
    for i in range(delete_buttons.count()):
        new_list.append(delete_buttons.nth(i).text_content())

    assert len(lista_elemente) == len(new_list)+1
    for i in range(len(new_list)):
        expect(delete_buttons.nth(i)).to_have_text("Delete")


def test_delete_buttons_text_list_updates(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    lista_elemente = []
    for i in range(delete_buttons.count()):
        lista_elemente.append(delete_buttons.nth(i).text_content())
    delete_buttons.nth(0).click()
    delete_buttons.nth(3).click()
    new_list = []
    for i in range(delete_buttons.count()):
        new_list.append(delete_buttons.nth(i).text_content())

    assert len(new_list) == 3
    for i in range(len(new_list)):
        expect(delete_buttons.nth(i)).to_have_text("Delete")

def test_add_remove_elements_full_flow(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    element_list = []
    for i in range(delete_buttons.count()):
        element_list.append(delete_buttons.nth(i).text_content())
    delete_buttons.nth(4).click()
    delete_buttons.nth(0).click()
    delete_buttons.nth(1).click()
    new_list = []
    for i in range(delete_buttons.count()):
        new_list.append(delete_buttons.nth(i).text_content())

    assert len(new_list) == 2
    for i in range(len(new_list)):
        expect(delete_buttons.nth(i)).to_have_text("Delete")
    while delete_buttons.count() > 0:
        delete_buttons.nth(0).click()
    expect(delete_buttons).to_have_count(0)




def test_remove_buttons_from_end_to_start(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    for i in range(delete_buttons.count()-1,-1,-1):
        delete_buttons.nth(i).click()
    expect(delete_buttons).to_have_count(0)

def get_delete_buttons_text(page):
    delete_buttons = page.locator("#elements button")
    element_list = []
    for i in range(delete_buttons.count()):
        element_list.append(delete_buttons.nth(i).text_content())
    return element_list


def test_collect_delete_buttons_text(page):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page, 4)
    lista = get_delete_buttons_text(page)
    for i in range(len(lista)):
        assert lista[i] == "Delete"
    assert len(lista) == 4

def add_number_of_elements(page,number):
    page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
    add_elements(page,number)
def test_delete_buttons_text_helper_after_changes(page):
    add_number_of_elements(page,6)
    lista_unu = get_delete_buttons_text(page)
    delete_buttons = page.locator("#elements button")
    delete_buttons.nth(0).click()
    delete_buttons.nth(4).click()
    lista_doi = get_delete_buttons_text(page)
    assert  len(lista_unu) == len(lista_doi)+2
    for i in range(len(lista_doi)):
        assert lista_doi[i] == "Delete"
    assert lista_unu != lista_doi

def test_delete_buttons_text_order_preserved(page):
    add_number_of_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    lista_unu = get_delete_buttons_text(page)
    delete_buttons.nth(2).click()
    lista_doi = get_delete_buttons_text(page)
    assert len(lista_unu) == len(lista_doi) + 1
    assert delete_buttons.nth(0).text_content() == lista_unu[0]
    assert delete_buttons.nth(3).text_content() == lista_doi[3]


def test_delete_buttons_text_matches_expected_list(page):
    add_number_of_elements(page, 3)
    delete_buttons = page.locator("#elements button")
    list = get_delete_buttons_text(page)
    expected = ["Delete", "Delete", "Delete"]
    assert list == expected

def test_delete_buttons_count_matches_text_count(page):
    add_number_of_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    texts = get_delete_buttons_text(page)
    assert len(texts) == delete_buttons.count()
    delete_buttons.nth(1).click()
    texts_new = get_delete_buttons_text(page)
    assert len(texts_new) == delete_buttons.count()


def test_delete_buttons_text_count_stays_consistent(page):
    add_number_of_elements(page, 5)
    delete_buttons = page.locator("#elements button")
    texts_before = get_delete_buttons_text(page)
    delete_buttons.nth(4).click()
    delete_buttons.nth(0).click()
    texts_after = get_delete_buttons_text(page)
    assert len(texts_before) == len(texts_after)+2
    for i in range(len(texts_after)):
        assert texts_after[i] == "Delete"
    assert len(texts_after) == delete_buttons.count()


def test_delete_buttons_text_helper_returns_empty_list(page):
    add_number_of_elements(page, 3)
    delete_buttons = page.locator("#elements button")

    for i in range(delete_buttons.count()-1,-1,-1):
        delete_buttons.nth(i).click()

    texts = get_delete_buttons_text(page)
    assert len(texts) == 0


def test_get_delete_buttons_text_returns_same_after_rebuild(page):
    add_number_of_elements(page, 4)
    delete_buttons = page.locator("#elements button")

    for i in range(delete_buttons.count()-1,-1,-1):
        delete_buttons.nth(i).click()
    texts_before = get_delete_buttons_text(page)
    assert texts_before == []

    add_number_of_elements(page, 4)

    texts_after = get_delete_buttons_text(page)
    assert texts_before == texts_after

def test_get_delete_buttons_text_returns_same_count_as_helper(page):
    add_number_of_elements(page, 7)
    delete_buttons = page.locator("#elements button")

    texts = get_delete_buttons_text(page)

    assert  len(texts) == delete_buttons.count()
    delete_buttons.nth(1).click()
    delete_buttons.nth(1).click()

    texts_doi = get_delete_buttons_text(page)
    assert len(texts_doi) == delete_buttons.count()


def test_deleted_buttons_count_matches_removed_count(page):
    add_number_of_elements(page, 7)
    delete_buttons = page.locator("#elements button")
    texts = get_delete_buttons_text(page)
    initial_count = len(texts)

    removed = 3

    for i in range(removed):
        delete_buttons.nth(1).click()

    texts_final = get_delete_buttons_text(page)

    final_count = len(texts_final)

    assert final_count == initial_count - 1

def test_delete_buttons_count_changes_each_step(page):
    add_number_of_elements(page, 7)

    delete_buttons = page.locator("#elements button")

    previous_count = delete_buttons.count()

    for i in range(previous_count - 1, -1, -1):

        delete_buttons.nth(i).click()

        new_count = delete_buttons.count()



        assert new_count == previous_count - 1

        previous_count = new_count

    assert delete_buttons.count() == 0


def test_delete_buttons_text_count_matches_helper_each_step(page):
    add_number_of_elements(page, 5)

    delete_buttons = page.locator("#elements button")

    previous_count = delete_buttons.count()

    for i in range(previous_count - 1, -1, -1):

        delete_buttons.nth(i).click()

        new_count = delete_buttons.count()

        assert new_count == previous_count - 1

        assert len(get_delete_buttons_text(page)) == delete_buttons.count()

        previous_count = new_count

    assert get_delete_buttons_text(page) == []


def test_delete_buttons_text_never_changes(page):
    add_number_of_elements(page, 6)

    delete_buttons = page.locator("#elements button")


    texts_before = get_delete_buttons_text(page)

    for i in range(2):
        delete_buttons.nth(1).click()

    texts_after = get_delete_buttons_text(page)

    assert len(texts_after) == len(texts_before)-2

    for i in range(len(texts_after)):
        assert texts_after[i] in texts_before


def test_delete_buttons_text_helper_updates_after_each_delete(page):
    add_number_of_elements(page, 4)

    delete_buttons = page.locator("#elements button")

    texts = get_delete_buttons_text(page)

    previous_count = len(texts)

    for i in range(previous_count - 1, -1, -1):

        delete_buttons.nth(i).click()

        new_texts = get_delete_buttons_text(page)

        new_count = len(new_texts)

        assert new_count == delete_buttons.count()

        assert new_count == previous_count - 1

        texts = new_texts
        previous_count = new_count

    assert get_delete_buttons_text(page) == []


def test_delete_buttons_text_count_matches_helper(page):
    add_number_of_elements(page, 6)

    delete_buttons = page.locator("#elements button")

    texts = get_delete_buttons_text(page)

    assert len(texts) == delete_buttons.count()

    delete_buttons.nth(1).click()

    new_texts = get_delete_buttons_text(page)

    assert len(new_texts) == len(texts) -1


def test_helper_count_matches_ui_after_multiple_deletes(page):
    add_number_of_elements(page, 8)

    delete_buttons = page.locator("#elements button")

    texts_before = get_delete_buttons_text(page)

    assert len(texts_before) == delete_buttons.count()

    for i in range(3):
        delete_buttons.nth(1).click()

    texts_after = get_delete_buttons_text(page)

    assert len(texts_after) == delete_buttons.count()

    assert len(texts_after) == len(texts_before)-2



def test_delete_buttons_count_equals_helper_before_and_after(page):
    add_number_of_elements(page, 5)

    delete_buttons = page.locator("#elements button")

    texts_before = get_delete_buttons_text(page)

    assert len(texts_before) == delete_buttons.count()

    delete_buttons.nth(4).click()
    delete_buttons.nth(0).click()

    texts_after = get_delete_buttons_text(page)

    assert len(texts_after) == delete_buttons.count()

    assert len(texts_after) == len(texts_before) - 2


def test_delete_buttons_helper_returns_less_items_after_delete(page):
    add_number_of_elements(page, 8)

    delete_buttons = page.locator("#elements button")

    texts_before = get_delete_buttons_text(page)

    assert len(texts_before) == delete_buttons.count()

    delete_buttons.nth(1).click()

    texts_after = get_delete_buttons_text(page)

    assert len(texts_after) == delete_buttons.count()

    assert  len(texts_after) != len(texts_before)

    assert len(texts_after) == len(texts_before)-1


def test_delete_buttons_text_helper_returns_same_type(page):
    add_number_of_elements(page, 8)

    delete_buttons = page.locator("#elements button")

    texts = get_delete_buttons_text(page)

    assert type(texts) == list

    assert len(texts) != 0

    assert  type(texts[1]) == str



def test_delete_buttons_helper_returns_only_strings(page):
    add_number_of_elements(page, 8)

    delete_buttons = page.locator("#elements button")

    texts = get_delete_buttons_text(page)

    assert type(texts) == list

    for i in range(len(texts)):
        assert type(texts[i]) == str
        assert texts[i] != ""



def test_delete_buttons_first_and_last_text_stay_valid(page):
    add_number_of_elements(page, 6)

    delete_buttons = page.locator("#elements button")

    texts_before = get_delete_buttons_text(page)

    delete_buttons.nth(0).click()

    texts_after = get_delete_buttons_text(page)

    assert len(texts_after) != 0

    assert type(texts_after[0]) == str
    assert type(texts_after[len(texts_after)-1]) == str

    assert len(texts_after) == len(texts_before) - 1

def test_get_delete_buttons_text_returns_new_list_after_delete(page):
    add_number_of_elements(page, 6)

    delete_buttons = page.locator("#elements button")

    texts_before = get_delete_buttons_text(page)

    delete_buttons.nth(0).click()

    texts_after = get_delete_buttons_text(page)

    assert type(texts_after) == list
    assert type(texts_before) == list
    assert len(texts_after) == len(texts_before)-1
    assert len(texts_after) != 0


def test_get_delete_buttons_text_items_are_not_empty(page):
    add_number_of_elements(page, 5)

    delete_buttons = page.locator("#elements button")

    texts = get_delete_buttons_text(page)

    assert  type(texts) == list
    assert len(texts) != 0

    for i in range(len(texts)) :
        assert texts[i] != ""


def test_only_one_checkbox_changes_state(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    counter = checkboxes.count()
    checkbox_states = []
    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            checkbox_states.append("checked")
        else:
            checkbox_states.append("unchecked")

    checkboxes.nth(0).click()
    new_checkbox_states = []

    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            new_checkbox_states.append("checked")
        else:
            new_checkbox_states.append("unchecked")



    changed_checkbox = 0
    for i in range(counter):

        if i == changed_checkbox:
            assert checkbox_states[i] != new_checkbox_states[i]

        else:
            assert checkbox_states[i] == new_checkbox_states[i]



def test_click_checkbox_twice_returns_initial_state(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkboxes = page.locator("input[type='checkbox']")
    counter = checkboxes.count()
    checkbox_states = []

    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            checkbox_states.append("checked")
        else:
            checkbox_states.append("unchecked")

    checkboxes.nth(0).click()
    checkboxes.nth(0).click()

    new_checkbox_states = []

    for i in range(counter):
        if checkboxes.nth(i).is_checked():
            new_checkbox_states.append("checked")
        else:
            new_checkbox_states.append("unchecked")

    assert checkbox_states[0] == new_checkbox_states[0]

import random
def test_checkbox_returns_to_initial_state_after_even_clicks(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox = page.locator("input[type='checkbox']").nth(0)
    checkbox_state_before = checkbox.nth(0).is_checked()

    clicks = random.randrange(2, 11, 2)

    for i in range(clicks):
        checkbox.click()

    checkbox_state_after = checkbox.nth(0).is_checked()

    assert checkbox_state_before == checkbox_state_after

def test_checkbox_changes_state_after_odd_clicks(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox = page.locator("input[type='checkbox']").nth(0)
    checkbox_state_before = checkbox.nth(0).is_checked()

    clicks = random.randrange(1, 11, 2)

    for i in range(clicks):
        checkbox.click()

    checkbox_state_after = checkbox.nth(0).is_checked()

    assert checkbox_state_before != checkbox_state_after

def test_second_checkbox_state_does_not_change_when_first_clicked(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_two = page.locator("input[type='checkbox']").nth(1)
    checkbox_one_state = checkbox_one.is_checked()
    checkbox_two_state = checkbox_two.is_checked()

    checkbox_one.click()

    checkbox_one_state_after = checkbox_one.is_checked()
    checkbox_two_state_after = checkbox_two.is_checked()

    assert checkbox_one_state != checkbox_one_state_after
    assert checkbox_two_state == checkbox_two_state_after


def test_both_checkboxes_return_to_initial_state_after_even_clicks(page):

    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_two = page.locator("input[type='checkbox']").nth(1)
    checkbox_one_state = checkbox_one.is_checked()
    checkbox_two_state = checkbox_two.is_checked()

    clicks = random.randrange(2, 11, 2)

    for i in range(clicks):
        checkbox_one.click()
        checkbox_two.click()

    checkbox_one_state_after = checkbox_one.is_checked()
    checkbox_two_state_after = checkbox_two.is_checked()

    assert checkbox_one_state == checkbox_one_state_after
    assert checkbox_two_state == checkbox_two_state_after

def test_checkboxes_with_different_click_parity_end_in_different_states(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_two = page.locator("input[type='checkbox']").nth(1)
    checkbox_one_state = checkbox_one.is_checked()
    checkbox_two_state = checkbox_two.is_checked()

    clicks_par = random.randrange(2, 11, 2)
    clicks_impar= random.randrange(1, 11, 2)

    for i in range(clicks_par):
        checkbox_one.click()
    for i in range(clicks_impar):
        checkbox_two.click()

    checkbox_one_state_after = checkbox_one.is_checked()
    checkbox_two_state_after = checkbox_two.is_checked()

    assert checkbox_one_state == checkbox_one_state_after
    assert checkbox_two_state != checkbox_two_state_after


def test_checkboxes_can_end_in_same_state_after_different_click_counts(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_two = page.locator("input[type='checkbox']").nth(1)
    checkbox_one_state = checkbox_one.is_checked()
    checkbox_two_state = checkbox_two.is_checked()

    clicks_one = random.randrange(2, 11, 2)
    clicks_two = random.randrange(12, 24, 2)


    for i in range(clicks_one):
        checkbox_one.click()
    for i in range(clicks_two):
        checkbox_two.click()

    checkbox_one_state_after = checkbox_one.is_checked()
    checkbox_two_state_after = checkbox_two.is_checked()

    assert checkbox_one_state == checkbox_one_state_after
    assert checkbox_two_state == checkbox_two_state_after


def test_checkbox_state_after_total_odd_number_of_clicks(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_one_state = checkbox_one.is_checked()

    clicks_one = random.randrange(2, 11, 2)
    clicks_two = random.randrange(1, 11, 2)

    total_clicks = clicks_two + clicks_one

    for i in range(total_clicks):
        checkbox_one.click()

    checkbox_one_state_after = checkbox_one.is_checked()

    assert checkbox_one_state != checkbox_one_state_after

def test_checkbox_state_is_same_for_same_total_even_clicks_in_different_groups(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_one_state = checkbox_one.is_checked()

    clicks_one = 4
    clicks_two = 6

    for i in range(clicks_one):
        checkbox_one.click()

    checkbox_one_state_after = checkbox_one.is_checked()

    assert checkbox_one_state == checkbox_one_state_after

    for i in range(clicks_two):
        checkbox_one.click()

    checkbox_one_state_after = checkbox_one.is_checked()

    assert checkbox_one_state == checkbox_one_state_after


def test_checkbox_can_be_forced_to_known_state(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_one.set_checked(True)
    assert  checkbox_one.is_checked()
    checkbox_one.set_checked(False)
    assert not checkbox_one.is_checked()

def test_setting_one_checkbox_does_not_change_other_checkbox(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_two = page.locator("input[type='checkbox']").nth(1)

    checkbox_two_state = checkbox_two.is_checked()

    checkbox_one.set_checked(True)

    assert checkbox_one.is_checked()

    checkbox_two_state_after = checkbox_two.is_checked()

    assert checkbox_two_state == checkbox_two_state_after

    checkbox_one.set_checked(False)

    checkbox_two_state_after_Second = checkbox_two.is_checked()

    assert not checkbox_one.is_checked()

    assert checkbox_two_state_after_Second == checkbox_two_state_after



def test_set_checked_true_on_checked_checkbox_does_not_change_state(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_two = page.locator("input[type='checkbox']").nth(1)

    checkbox_two_state = checkbox_two.is_checked()

    checkbox_two.set_checked(True)

    assert checkbox_two.is_checked()
    assert checkbox_two_state == True

    checkbox_two.set_checked(True)

    assert checkbox_two_state == True

def test_set_checked_false_on_unchecked_checkbox_does_not_change_state(page):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox_one = page.locator("input[type='checkbox']").nth(0)
    checkbox_two = page.locator("input[type='checkbox']").nth(1)

    checkbox_one_state = checkbox_one.is_checked()


    checkbox_one.set_checked(False)

    assert checkbox_one.is_checked() == False

    assert checkbox_one_state == False


def test_dropdown_selection_changes_selected_option(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("1")

    expect(dropdown).to_have_value("1")

    dropdown.select_option("2")

    expect(dropdown).to_have_value("2")


def test_dropdown_keeps_last_selected_value(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("1")

    dropdown.select_option("2")

    dropdown.select_option("1")

    expect(dropdown).to_have_value("1")

    expect(dropdown).not_to_have_value("2")

def test_dropdown_has_empty_value_before_selection(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.click()

    expect(dropdown).to_have_value("")


def test_dropdown_value_changes_after_selection(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    initial_value = dropdown.input_value()

    dropdown.select_option("2")

    new_value = dropdown.input_value()

    assert initial_value != new_value

    expect(dropdown).to_have_value("2")

def test_dropdown_can_switch_between_options(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("1")

    value_one = dropdown.input_value()

    assert value_one == "1"

    dropdown.select_option("2")

    value_two = dropdown.input_value()

    assert value_two == "2"

    dropdown.select_option("1")

    value_three = dropdown.input_value()

    assert value_three == "1"


def test_selecting_same_dropdown_option_twice_keeps_same_value(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("1")

    value_one = dropdown.input_value()

    dropdown.select_option("1")

    value_two = dropdown.input_value()

    assert  value_two == value_one
    expect(dropdown).to_have_value("1")


def test_dropdown_contains_expected_options(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("option")

    option_list = []

    for i in range(dropdown.count()):
        option_list.append(dropdown.nth(i).text_content())

    expected_list = ["Please select an option" , "Option 1", "Option 2"]

    assert option_list == expected_list


def test_dropdown_options_have_expected_values(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("option")

    option_list = []

    for i in range(dropdown.count()):
        option_list.append(dropdown.nth(i).get_attribute("value"))

    expected_list = ["", "1", "2"]

    assert option_list == expected_list


def test_dropdown_selected_option_text_matches_value(page):
    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("2")

    expect(dropdown).to_have_value("2")
    expect(page.locator("option:checked")).to_have_text("Option 2")


def test_dropdown_selected_option_changes_after_new_selection(page):

    page.goto("https://the-internet.herokuapp.com/dropdown")

    dropdown = page.locator("#dropdown")

    dropdown.select_option("1")

    text_unu = page.locator("option:checked").text_content()

    dropdown.select_option("2")

    text_doi = page.locator("option:checked").text_content()

    assert text_doi != text_unu
    assert text_unu == "Option 1"
    assert text_doi == "Option 2"































































@pytest.mark.parametrize("clicks, expected_to_change", [
    (1, True),   # Odd
    (2, False),  # Even
    (3, True),   # Odd
    (4, False),  # Even
    (5, True)    # Odd
])
def test_checkbox_parity_parametrized(page, clicks, expected_to_change):
    page.goto("https://the-internet.herokuapp.com/checkboxes")
    checkbox = page.locator("input[type='checkbox']").nth(0)
    
    initial_state = checkbox.is_checked()
    
    for _ in range(clicks):
        checkbox.click()
        
    final_state = checkbox.is_checked()
    
    if expected_to_change:
        assert initial_state != final_state, f"Expected state to change after {clicks} clicks"
    else:
        assert initial_state == final_state, f"Expected state to remain the same after {clicks} clicks"




def test_dynamic_loading_manual_v2(page):
    # Navigăm la pagina corectă pentru Dynamic Loading (Exemplul 2)
    page.goto("https://the-internet.herokuapp.com/dynamic_loading/2")
    
    # Identificăm butonul Start folosind get_by_role (sintaxa de Python cu name="Start")
    # Observă: în Python folosim egal (=) nu două puncte (:) pentru parametri
    page.get_by_role("button", name="Start").click()
    
    # Identificăm elementul unde va apărea textul final
    # Acesta are id="finish" în codul HTML
    finish_element = page.locator("#finish")
    
    # Folosim expect pentru a aștepta și verifica textul
    # Timeout-ul este de 10 secunde pentru că animația de loading durează vreo 5
    expect(finish_element).to_have_text("Hello World!", timeout=10000)


def test_js_alerts(page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.on("dialog", lambda dialog: dialog.accept())

    page.get_by_role("button", name="Click for JS Alert").click()

    locator = page.locator("#result")

    expect(locator).to_have_text("You successfully clicked an alerrt!")


def test_js_alerts_deny(page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.on("dialog", lambda dialog: dialog.dismiss())

    page.get_by_role("button", name="Click for JS Confirm").click()

    locator = page.locator("#result")

    expect(locator).to_have_text("You clicked: Cancel")

def test_iframe(page):
    page.goto("https://the-internet.herokuapp.com/iframe")

    frame = page.frame_locator("#mce_0_ifr")

    frame.locator("#tinymce").clear()
    frame.locator("#tinymce").fill("Salut Gemini!")

    expect(frame.locator("#tinymce")).to_have_text("Salut Gemini!")


def test_drag_and_drop(page):
    page.goto("https://the-internet.herokuapp.com/drag_and_drop")

    page.locator("#column-a").drag_to(page.locator("#column-b"))

    expect(page.locator("#column-a")).to_have_text("B")



def test_file_upload(page):
    page.goto("https://the-internet.herokuapp.com/upload")

    page.set_input_files("#file-upload", "test_file.txt")

    page.locator("#file-submit").click()

    expect(page.locator("#uploaded-files")).to_have_text("test_file.txt")








def test_file_upload_final(page):
    import os
    # Gasim calea absoluta catre folderul curent
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "test_file_final.txt")
    
    # Cream fisierul
    with open(file_path, "w") as f:
        f.write("test content")

    page.goto("https://the-internet.herokuapp.com/upload")
    
    # Incarcam fisierul folosind calea completa
    page.set_input_files("#file-upload", file_path)
    page.locator("#file-submit").click()
    
    # Verificam rezultatul
    expect(page.locator("#uploaded-files")).to_have_text("test_file_final.txt")

def test_multiple_windows(page):
    # Navigăm la pagina care deschide ferestre noi
    page.goto("https://the-internet.herokuapp.com/windows")
    
    # În Playwright, un tab nou este un eveniment. 
    # Trebuie să-i spunem browserului să "aștepte" un pop-up în timp ce dăm click.
    with page.expect_popup() as popup_info:
        page.get_by_text("Click Here").click()
    
    # Salvăm noul tab într-o variabilă numită 'new_page'
    new_page = popup_info.value
    
    # Acum verificăm că tab-ul nou s-a deschis și are textul corect
    # Atenție: folosim 'new_page' pentru verificare, nu 'page'!
    expect(new_page.locator("h3")).to_have_text("New Window")
    
    # Opțional: Putem verifica și că în tab-ul vechi a rămas textul original
    expect(page.locator("h3")).to_have_text("Opening a new window")


def test_hover_user(page):
    page.goto("https://the-internet.herokuapp.com/hovers")


    page.get_by_role("img", name="User Avatar").first.hover()


    expect(page.get_by_role("heading", name="name: user1")).to_be_visible()



def challenging_dom(page):
    page.goto("https://the-internet.herokuapp.com/challenging_dom")



def test_challenging_dom_unique_locator(page):
    # Navigam la pagina cu tabelul dinamic
    page.goto("https://the-internet.herokuapp.com/challenging_dom")
    
    # STRATEGIA ANCOREI:
    # 1. Identificam randul (tr) care contine textul unic "Iuvaret2"
    # Folosim .filter(has_text=...) pentru a izola acel rand
    target_row = page.locator("tr").filter(has_text="Iuvaret2")
    
    # 2. Acum cautam link-ul "edit" DOAR in interiorul acelui rand
    # Chiar daca sunt 10 link-uri de "edit" pe pagina, noi il gasim pe cel corect
    target_row.get_by_role("link", name="edit").click()
    
    # Verificam ca actiunea a avut succes verificand URL-ul
    # Pe acest site, dupa click pe edit, se adauga #edit la URL
    expect(page).to_have_url(re.compile(r".*#edit"))
