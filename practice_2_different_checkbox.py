import time
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = uc.ChromeOptions()
driver = uc.Chrome(options=options, version_main=146)

try:
    driver.get("https://demo.opencart.com/")
    driver.implicitly_wait(20)
    wait = WebDriverWait(driver, 10)

    # YOUR AUTOMATION CODE HERE

    # 3. Handle the Toggle (Privacy Policy)
    # We use the 'name' attribute from your previous inspection
    privacy_toggle = wait.until(EC.presence_of_element_located((By.NAME, "agree")))

    # Scroll into view just in case it's at the bottom
    driver.execute_script("arguments[0].scrollIntoView(true);", privacy_toggle)
    time.sleep(1)

    if not privacy_toggle.is_selected():
        print("Switching toggle ON...")
        driver.execute_script("arguments[0].click();", privacy_toggle)

    # 4. Click the Continue Button
    # Selector based on your screenshot: button inside the 'text-end' div
    continue_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary")))

    print("Clicking Continue...")
    continue_btn.click()

    # Wait a moment to see the result (e.g., validation errors or success)
    time.sleep(5)

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # 5. Safe Cleanup
    print("Closing browser...")
    driver.quit()