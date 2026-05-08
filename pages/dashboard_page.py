from pages.base_page import BasePage
from locators.dashboard_locators import DashboardLocators
from selenium.webdriver.common.by import By   # ← This was missing
import time

class DashboardPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def is_dashboard_loaded(self):
        return self.is_visible(DashboardLocators.DASHBOARD_TITLE, timeout=15)

    def click_start_or_continue(self):
        """Click Start or Continue button with multiple fallback methods"""
        print("🔍 Looking for Start/Continue button...")
        
        try:
            # Primary attempt using locator
            self.click(DashboardLocators.START_CONTINUE_BUTTON)
            print("✅ Clicked 'Continue Application Form' / 'Start Application'")
            return True
            
        except:
            try:
                # JavaScript fallback - very reliable
                button = self.driver.find_element(By.XPATH, 
                    "//a[contains(text(),'Continue Application Form')] | "
                    "//a[contains(text(),'Start Application')] | "
                    "//a[contains(@href, '/Applications/Create')]"
                )
                self.driver.execute_script("arguments[0].click();", button)
                print("✅ Clicked using JavaScript fallback")
                return True
            except Exception as e:
                print("❌ All attempts to click button failed")
                self.take_screenshot("continue_button_failed.png")
                raise e