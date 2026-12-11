from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, browser):
        self.browser = browser
    
    def open(self):
        self.browser.get("https://www.saucedemo.com")
    
    def enter_username(self, username):
        self.browser.find_element(By.ID, "user-name").send_keys(username)
    
    def enter_password(self, password):
        self.browser.find_element(By.ID, "password").send_keys(password)
    
    def click_login(self):
        self.browser.find_element(By.ID, "login-button").click()

    def get_error_message(self):
        error_element = self.browser.find_element(By.CLASS_NAME, "error-message-container")
        return error_element.text