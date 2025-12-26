import pytest
from playwright.sync_api import sync_playwright
from pages.amazonLoginPage import loginPage

@pytest.fixture(scope="session")
def page():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=False, slow_mo=3000)
        page = browser.new_page()
        yield page
        browser.close()
