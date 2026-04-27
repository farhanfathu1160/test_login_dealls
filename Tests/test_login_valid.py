from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
    
        login = LoginPage(page)
        
        username = "farhan.fathu1160@gmail.com"
        password = "Qwnmopzx1"
        expected = "Cari Lowongan Kerja Pakai "
    
    
        login.open()
        login.entry_login()
        login.login(username,password)
        text = login.get_message_valid()
            
        assert expected in text, f"[{username}/{password}] Expected '{expected}' but got '{text}'"

        browser.close()
    