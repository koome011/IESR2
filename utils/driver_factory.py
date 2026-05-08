from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from config import Config
import os

def get_driver():
    """Create and return WebDriver using your local chromedriver"""
    
    # Create necessary folders
    os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)
    os.makedirs(Config.LOG_DIR, exist_ok=True)
    
    if Config.BROWSER.lower() == "chrome":
        options = webdriver.ChromeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        service = Service(Config.CHROME_DRIVER_PATH)
        driver = webdriver.Chrome(service=service, options=options)
    
    else:
        raise ValueError(f"Browser '{Config.BROWSER}' not supported yet.")
    
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    return driver