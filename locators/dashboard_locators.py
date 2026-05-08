from selenium.webdriver.common.by import By

class DashboardLocators:
    DASHBOARD_TITLE = (By.XPATH, "//h1[contains(text(),'Applicant Dashboard')]")
    
    START_CONTINUE_BUTTON = (By.XPATH, 
        "//a[contains(text(),'Continue Application Form')] | "
        "//a[contains(text(),'Start Application')] | "
        "//a[contains(@href, '/Applications/Create')] | "
        "//a[contains(@class, 'btn-primary')]"
    )