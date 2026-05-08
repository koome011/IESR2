from selenium.webdriver.common.by import By

class LoginLocators:
    # Email or Admission Number
    EMAIL_OR_ADMISSION = (By.ID, "Input_EmailOrAdmission")
    
    # Password
    PASSWORD = (By.ID, "Input_Password")
    
    # Login Button
    LOGIN_BUTTON = (By.ID, "login-submit")
    
    # Alternative locator for button
    LOGIN_BUTTON_BY_TEXT = (By.XPATH, "//button[contains(text(), 'Sign in')]")
    
    # After login indicators
    DASHBOARD_INDICATOR = (By.XPATH, "//h1[contains(text(),'Dashboard')] | //a[contains(@href, 'Logout')] | //div[contains(@class, 'dashboard')]")
    
    # Error message
    ERROR_MESSAGE = (By.XPATH, "//span[contains(@class, 'text-danger')] | //div[contains(@class, 'alert')]")