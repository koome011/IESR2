from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)   # Explicit wait

    def click(self, locator):
        """Click on element with fallback for intercepted clicks"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        
        # Scroll element into view (center of viewport)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)
        
        try:
            element.click()
        except Exception as e:
            # If element is still intercepted, use JavaScript click
            if "element click intercepted" in str(e):
                self.driver.execute_script("arguments[0].click();", element)
            else:
                raise

    def enter_text(self, locator, text):
        """Enter text into field"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Get text from element"""
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def is_visible(self, locator, timeout=10):
        """Check if element is visible"""
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def take_screenshot(self, filename):
        """Take screenshot"""
        self.driver.save_screenshot(f"screenshots/{filename}")