from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def select2_dropdown(driver, select_id, option_text):
    """Handle Select2 dropdowns - scroll and click with fallback"""
    option_text = str(option_text or "").strip()
    normalized_text = option_text.lower()
    option_xpath = (
        "//li[contains(translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), '"
        f"{normalized_text}')]")

    try:
        # Click on the dropdown to open it
        try:
            dropdown = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, f"select2-{select_id}-container"))
            )
        except TimeoutException:
            dropdown = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, f"//span[contains(@class,'select2-selection__rendered') and contains(@id,'{select_id}')]") )
            )
        
        # Scroll dropdown into view
        driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
        time.sleep(0.5)
        
        try:
            dropdown.click()
        except Exception as e:
            if "element click intercepted" in str(e):
                driver.execute_script("arguments[0].click();", dropdown)
            else:
                raise
        
        time.sleep(1)

        # Search input inside dropdown
        search_input = WebDriverWait(driver, 8).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "select2-search__field"))
        )
        search_input.clear()
        search_input.send_keys(option_text)
        time.sleep(1.5)

        # Click the matching option
        try:
            option = WebDriverWait(driver, 8).until(
                EC.element_to_be_clickable((By.XPATH, option_xpath))
            )
            option.click()
        except TimeoutException:
            options = driver.find_elements(By.XPATH, option_xpath)
            if not options:
                raise
            driver.execute_script("arguments[0].scrollIntoView(true);", options[0])
            driver.execute_script("arguments[0].click();", options[0])

        print(f"✅ Selected '{option_text}' in dropdown")
        time.sleep(1)

    except Exception as e:
        msg = f"Select2 dropdown error for '{option_text}' (select_id={select_id}): {repr(e)}"
        print(f"⚠️ Could not select {option_text}: {msg}")
        raise Exception(msg) from e