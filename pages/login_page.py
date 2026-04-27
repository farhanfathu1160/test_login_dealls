class LoginPage:
    def __init__(self,page):
        self.page = page
    
    def open(self):
        self.page.goto("https://dealls.com/") 
    def entry_login(self):
        # Wait for page to load and click login button
        self.page.wait_for_load_state("load")
        self.page.click("#dealls-navbar-login-btn") 
    
    def login(self, username, password):
        self.page.fill("#basic_email", username)
        self.page.fill("#basic_password", password)
        self.page.click("button[type='submit']")
    
    def get_message_valid(self):
        msg = self.page.locator("text=Cari Lowongan Kerja Pakai ")
        msg.wait_for()
        return msg.text_content().strip()
    def get_message_invalid_pw(self):
        msg = self.page.locator("text=Password WRONG")
        msg.wait_for()
        return msg.text_content().strip()
    def get_message_invalid_email(self):
        msg = self.page.locator("text=Email Not found")
        msg.wait_for()
        return msg.text_content().strip()
    def get_message_miss_pw(self):
        msg = self.page.locator("text=Missing password")
        msg.wait_for()
        return msg.text_content().strip()
    def get_message_miss_email(self):
        msg = self.page.locator("text=Missing email")
        msg.wait_for()
        return msg.text_content().strip()