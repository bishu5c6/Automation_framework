from selenium import webdriver
from selenium.webdriver.common.by import By
import undetected_chromedriver as uc
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


options = uc.ChromeOptions()
options.add_argument('--window-size=1920,1080')
driver = uc.Chrome(options=options, version_main=146)
try:
    # 3. Navigate to the page
    driver.get("https://demo.opencart.com/en-gb?route=account/login")

    # 4. Use Explicit Wait instead of sleep
    # This waits up to 10 seconds for the 'E-Mail Address' field to appear
    wait = WebDriverWait(driver, 10)
    email_field = wait.until(EC.presence_of_element_located((By.ID, "input-email")))

    print("Page loaded successfully. Title:", driver.title)

    # Example action: typing into the field
    email_field.send_keys("test@example.com")
    driver.find_element(By.XPATH, "//input[@name='agree']").click()
    # Keep visible for a few seconds to verify success
    time.sleep(5)

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # 5. Always quit the driver to free up memory
    driver.quit()



#practice2
# driver = webdriver.Chrome()
# driver.get("https://demo.opencart.com/en-gb?route=account/register")
# driver.find_element(By.XPATH,"//input[@name='agree']").click()
# time.sleep(5)