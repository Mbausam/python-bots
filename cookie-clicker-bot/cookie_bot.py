import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException, WebDriverException

# Keep browser open
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://g8hh.github.io/cookieclicker/")

# --- Helper Functions ---
def click_robust(element):
    try:
        element.click()
        return True
    except (StaleElementReferenceException, WebDriverException):
        return False

def get_text_robust(locator, max_retries=3):
    for _ in range(max_retries):
        try:
            element = driver.find_element(*locator)
            return element.text
        except StaleElementReferenceException:
            time.sleep(0.1)
        except Exception:
            return ""
    return ""

# --- Initialization ---
print("Initializing bot...")
try:
    lang_eng = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.ID, "langSelect-EN"))
    )
    lang_eng.click()
    print("Language selected.")
except Exception as e:
    print(f"Language selection skipped: {e}")

try:
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.ID, "bigCookie"))
    )
    cookie = driver.find_element(By.ID, "bigCookie")
except Exception as e:
    print(f"Big Cookie not found: {e}")
    driver.quit()
    exit()

# --- Configuration ---
# Strategy V2: "Save for the Best"
# 1. Identify the most expensive UNLOCKED product (even if we can't afford it yet).
# 2. Only buy that one. If we can't, wait. Don't spend money on cheap stuff.
# 3. ALWAYS buy upgrades if available.

CHECK_INTERVAL = 1  # Check often, but logic will decide whether to buy
GAME_DURATION = 60 * 5
timeout = time.time() + CHECK_INTERVAL
end_time = time.time() + GAME_DURATION

print("Bot started! Strategy: Saving for the most expensive unlocked item + Upgrades.")

while True:
    # Click the cookie 
    if not click_robust(cookie):
        try:
            cookie = driver.find_element(By.ID, "bigCookie")
        except:
            pass
    
    if time.time() > timeout:
        try:
            # 1. Buy Upgrades (always high priority)
            # Upgrades are usually div id="upgrade0", class="crate upgrade enabled"
            upgrades = driver.find_elements(By.CSS_SELECTOR, ".crate.upgrade.enabled")
            if upgrades:
                print(f"Buying upgrade (found {len(upgrades)})")
                click_robust(upgrades[0]) # Buy the first one found
            
            # 2. Buy Buildings (Save for Best)
            # Find all products that are NOT locked (unlocked means we can see them)
            # The class is usually "product unlocked enabled" or "product unlocked disabled"
            # We want the list of all products, look at the last one that is unlocked.
            # Unfortunately, Selenium might return all products including locked ones if they just have a different class.
            
            products = driver.find_elements(By.CSS_SELECTOR, ".product.unlocked")
            
            if products:
                # The last unlocked product is our target (highest tier available)
                target_product = products[-1]
                
                # Check if it is enabled (affordable)
                # We check the class attribute directly
                target_class = target_product.get_attribute("class")
                target_id = target_product.get_attribute("id")

                if "enabled" in target_class:
                    print(f"Buying Best Product: {target_id}")
                    click_robust(target_product)
                else:
                    # We can't afford the best one yet.
                    # CRITICAL: Do we buy the 2nd best?
                    # Pure "Save" strategy says NO. We wait.
                    # But if the best one is 1 Million and we make 10 cps, waiting is bad.
                    # Compromise: Pure save is usually better in early game (5 mins).
                    pass 

        except Exception as e:
            # Often happens if DOM updates mid-check
            pass
            
        timeout = time.time() + CHECK_INTERVAL
    
    if time.time() > end_time:
        break

# --- Final Stats ---
print("Time's up! Fetching stats...")
final_cps = get_text_robust((By.ID, "cookiesPerSecond"))
print(f"Final Result: {final_cps}")
