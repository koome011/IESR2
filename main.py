from utils.driver_factory import get_driver
from pages.login_page import IESRLoginPage
from pages.dashboard_page import DashboardPage
from pages.application_form_page import ApplicationFormPage
from config import Config
from logger import logger
import os
import time

def main():
    driver = None
    try:
        logger.info("🚀 Starting IESR Application Automation")

        driver = get_driver()
        driver.config = Config

        # Login
        login_page = IESRLoginPage(driver)
        email = os.getenv("EMAIL")
        password = os.getenv("PASSWORD")
        login_page.login(email, password)
        time.sleep(6)

        # Dashboard
                # Dashboard
        dashboard = DashboardPage(driver)
        if dashboard.is_dashboard_loaded():
            logger.info("✅ On Applicant Dashboard")
            dashboard.click_start_or_continue()      # Handles both cases
            time.sleep(3)
        else:
            logger.warning("⚠️ Dashboard not detected")

        # Application Form
        application = ApplicationFormPage(driver)
        
        # Test Data
        data_step1 = {
            "mobile": "+254700000000",           # ← Change to your number
            "title": "Mr",
            "dob": "01/01/1990",                     # ← Change to a valid date
            "gender": "Male",
            "marital_status": "Single",
            "nationality": "Kenya",
            "county": "NAIROBI"
        }

        data_step2 = {
            "guardian_name": "John Omweri",      # ← Change
            "guardian_contact": "+254711111111", # ← Change
            "relationship": "FATHER"             # or Mother, Guardian, etc.
        }

        data_step3 = {
            "examination_body": "KNEC",          # ← Change
            "examination_type": "KCSE",          # ← Change
            "mean_grade": "A",                   # ← Change
            "kcse_index": "1234/956"               # ← Change
        }

        try:
            application.fill_step_1(data_step1)
        except Exception as e:
            print(f"Step 1 failed: {e}")

        try:
            application.fill_step_2(data_step2)
        except Exception as e:
            print(f"Step 2 failed: {e}")
        
        try:            
            application.fill_step_3(data_step3)
        except Exception as e:
            print(f"Step 3 failed: {e}")

        #application.fill_step_1(data_step1)
        #application.fill_step_2(data_step2)

        input("\n🎉 Automation paused. Press Enter to close browser...")

    except Exception as e:
        logger.error(f"❌ Error: {str(e)}")
        if driver:
            driver.save_screenshot("screenshots/error.png")
    finally:
        if driver:
            driver.quit()

if __name__ == "__main__":
    main()