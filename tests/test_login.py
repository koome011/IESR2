import pytest
from utils.driver_factory import get_driver
from pages.login_page import IESRLoginPage
from config import Config

@pytest.fixture(scope="function")
def driver():
    driver = get_driver()
    driver.config = Config
    yield driver
    driver.quit()

def test_iesr_login(driver):
    login_page = IESRLoginPage(driver)
    
    email = "joelomosh@mailinator.com"      # Will use .env later
    password = "Qwerty!123"      # Will use .env later
    
    login_page.login(email, password)
    time.sleep(4)
    
    assert driver.current_url != Config.LOGIN_URL, "Login failed - Still on login page"
    print("✅ Test Login Passed")