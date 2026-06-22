from playwright.sync_api import sync_playwright

def run_expert_locator():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False)
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/challenging_dom")
        page.pause()
        browser.close()

if __name__ == "__main__":
    run_expert_locator()
