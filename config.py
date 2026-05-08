from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    BASE_URL = "https://iesrweb.agilebiz.co.ke"
    LOGIN_URL = f"{BASE_URL}/Identity/Account/Login"
    
    BROWSER = "chrome"
    HEADLESS = False
    IMPLICIT_WAIT = 3
    EXPLICIT_WAIT = 6
    
    # Local ChromeDriver Path
    CHROME_DRIVER_PATH = r"C:\Web Drivers\chromedriver-win64\chromedriver.exe"
    
    SCREENSHOT_DIR = "screenshots"
    LOG_DIR = "logs"