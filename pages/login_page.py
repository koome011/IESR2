from pages.base_page import BasePage
from locators.login_locators import LoginLocators

class IESRLoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def login(self, email_or_admission, password):
        """Login to IESR Portal"""
        if not email_or_admission or not password:
            raise ValueError("Login credentials are required.")

        self.driver.get(self.driver.config.LOGIN_URL)
        
        self.enter_text(LoginLocators.EMAIL_OR_ADMISSION, email_or_admission)
        self.enter_text(LoginLocators.PASSWORD, password)
        self.click(LoginLocators.LOGIN_BUTTON)
        
        print("Sign in button clicked")