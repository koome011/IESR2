from pages.base_page import BasePage
from locators.application_form_locators import ApplicationFormLocators
from utils.helpers import select2_dropdown
import time

class ApplicationFormPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def wait_for_form_to_load(self):
        print("⏳ Waiting for form to load...")
        time.sleep(2)
        try:
            # Wait for any form field
            self.is_visible(ApplicationFormLocators.MOBILE_NUMBER, timeout=15)
            print("✅ Form loaded successfully")
            return True
        except:
            print("⚠️ Form did not load as expected")
            self.take_screenshot("form_not_loaded.png")
            return False

    def fill_step_1(self, data: dict):
        if not self.wait_for_form_to_load():
            return
        
        try:
            self.enter_text(ApplicationFormLocators.MOBILE_NUMBER, data.get("mobile", ""))
            self.enter_text(ApplicationFormLocators.DATE_OF_BIRTH, data.get("dob", ""))
            
            select2_dropdown(self.driver, "title", data.get("title", "Mr"))
            select2_dropdown(self.driver, "gender", data.get("gender", "Male"))
            select2_dropdown(self.driver, "maritalStatus", data.get("marital_status", "Single"))
            select2_dropdown(self.driver, "nationality", data.get("nationality", "Kenya"))
            select2_dropdown(self.driver, "county", data.get("county", "Nairobi"))

            print("✅ Step 1 completed")
            self.click(ApplicationFormLocators.NEXT_BUTTON)
            time.sleep(4)
        except Exception as e:
            print(f"❌ Error in Step 1: {e}")
            self.take_screenshot("step1_error.png")
            raise

    def fill_step_2(self, data: dict):
        if not self.wait_for_form_to_load():
            return
            
        try:
            self.enter_text(ApplicationFormLocators.GUARDIAN_NAME, data.get("guardian_name", ""))
            self.enter_text(ApplicationFormLocators.GUARDIAN_CONTACT, data.get("guardian_contact", ""))

            select2_dropdown(self.driver, "relationship", data.get("relationship", "Father"))

            print("✅ Step 2 completed")
            self.click(ApplicationFormLocators.NEXT_BUTTON)
            time.sleep(4)
        except Exception as e:
            print(f"❌ Error in Step 2: {e}")
            self.take_screenshot("step2_error.png")
            raise
    
    def fill_step_3(self, data: dict):
        if not self.wait_for_form_to_load():
            return
            
        try:
            self.enter_text(ApplicationFormLocators.EXAMINATION_BODY, data.get("examination_body", ""))
            select2_dropdown(self.driver, ApplicationFormLocators.EXAMINATION_TYPE, data.get("examination_type", "KCSE"))
            select2_dropdown(self.driver, ApplicationFormLocators.MEAN_GRADE, data.get("mean_grade", "A"))
            self.enter_text(ApplicationFormLocators.KCSE_INDEX, data.get("kcse_index", ""))

            print("✅ Step 3 completed")
            self.click(ApplicationFormLocators.NEXT_BUTTON)
            time.sleep(4)
        except Exception as e:
            print(f"❌ Error in Step 3: {e}")
            self.take_screenshot("step3_error.png")
            raise