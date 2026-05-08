from selenium.webdriver.common.by import By

class ApplicationFormLocators:
    # Text Fields
    MOBILE_NUMBER = (By.NAME, "MobileNo")          # Most important
    DATE_OF_BIRTH = (By.NAME, "DateOfBirth")       # or ID if different

    # Select2 Dropdowns (by ID)
    TITLE = "title"
    GENDER = "gender"
    MARITAL_STATUS = "maritalStatus"
    NATIONALITY = "nationality"
    COUNTY = "county"

    # Step 2 - Guardian Information
    GUARDIAN_NAME = (By.NAME, "GuardianName")
    GUARDIAN_CONTACT = (By.NAME, "GuardianContacts")
    
    RELATIONSHIP = "relationship"          # Select2 dropdown

    # step 3 - Academic and Professional Details
    EXAMINATION_BODY = (By.NAME, "ExaminationBody")
    EXAMINATION_TYPE = "select2-examinationType-container"  # Select2 dropdown base ID
    MEAN_GRADE = "select2-meanGrade-container"  # Select2 dropdown base ID
    KCSE_INDEX = (By.NAME, "KCSEIndex")

    # Next Button
    NEXT_BUTTON = (By.XPATH, "//button[contains(text(),'Next')] | //button[contains(@class, 'btn') and contains(text(),'Next')]")
    PREVIOUS_BUTTON = (By.XPATH, "//button[contains(text(),'Previous')]")