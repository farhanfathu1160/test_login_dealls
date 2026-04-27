from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

def test_login():
    with sync_playwright() as p :
        browser = p.chromium.launch(headless = False)
        page = browser.new_page()
        login = LoginPage(page)
        
        username = ""
        password = "qwnmopzx1"
        expected = "Missing email"
        
      
        login.open()
        login.entry_login()
        login.login(username,password)
        text = login.get_message_miss_email()
        assert expected in text, f"[{username}/{password}] expected '{expected}' but got '{text}'"
        browser.close()