from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Keep the browser open after script finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://secure-retreat-92358.herokuapp.com/")

# Initialize Wait (up to 10 seconds)
wait = WebDriverWait(driver, 10)

def fill_field(by, value, text, name):
    try:
        element = wait.until(EC.presence_of_element_located((by, value)))
        element.send_keys(text)
        print(f"{name} entered.")
    except Exception as e:
        print(f"Could not find {name}: {e}")

# Use the helper function for inputs
fill_field(By.NAME, "fName", "Antigravity", "First Name")
fill_field(By.NAME, "lName", "Bot", "Last Name")
fill_field(By.NAME, "email", "test@example.com", "Email")

# Handle the submit button separately or with a similar logic
try:
    submit_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']")))
    submit_button.click()
    print("Form submitted!")
except Exception as e:
    print(f"Could not submit form: {e}")
