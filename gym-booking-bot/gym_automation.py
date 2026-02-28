"""
Gym Automation Bot - Snack & Lift Gym Booking
Interactive class booking with Playwright
"""
import sys
import os
from datetime import datetime
import time

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
from dotenv import load_dotenv

# ==================== CONFIGURATION ====================
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.env'))

ACCOUNT_EMAIL = os.getenv("GYM_EMAIL")
ACCOUNT_PASSWORD = os.getenv("GYM_PASSWORD")
ACCOUNT_NAME = os.getenv("GYM_ACCOUNT_NAME", "User")
GYM_URL = "https://appbrewery.github.io/gym/"
SCHEDULE_URL = "https://appbrewery.github.io/gym/schedule/"
BOOKINGS_URL = "https://appbrewery.github.io/gym/bookings/"
STORAGE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "playwright_data")

if not ACCOUNT_EMAIL or not ACCOUNT_PASSWORD:
    print("❌ Error: GYM_EMAIL and GYM_PASSWORD must be set in .env file")
    print("   Copy .env.example to .env and fill in your credentials")
    sys.exit(1)

# ==================== RETRY WRAPPER ====================
def retry(func, retries=3, description=None):
    for attempt in range(retries):
        try:
            return func()
        except Exception as e:
            if attempt < retries - 1:
                print(f"  ⚠️ Retry {attempt + 1}: {description or ''}")
                time.sleep(1)
            else:
                raise e

# ==================== LOGIN ====================
def login(page):
    def do_login():
        page.goto(GYM_URL, timeout=15000)
        if page.locator("#logout-button").is_visible(timeout=2000):
            print("✅ Already logged in!")
            return True
        page.click("#login-button")
        page.fill("#email-input", ACCOUNT_EMAIL)
        page.fill("#password-input", ACCOUNT_PASSWORD)
        page.click("#submit-button")
        page.wait_for_timeout(1000)
        if page.locator("text=User not found").is_visible():
            print("⚠️ Registering...")
            page.click("text=Need an account? Register")
            page.fill("#name-input", ACCOUNT_NAME)
            page.fill("#email-input", ACCOUNT_EMAIL)
            page.fill("#password-input", ACCOUNT_PASSWORD)
            page.click("#submit-button")
        page.wait_for_selector("#logout-button", timeout=10000)
        print("✅ Logged in!")
        return True
    return retry(do_login, description="Login")

# ==================== GET ALL CLASSES ====================
def get_all_classes(page):
    """Get all classes from schedule."""
    page.goto(SCHEDULE_URL)
    page.wait_for_timeout(2000)
    
    all_buttons = page.locator("[id^='book-button-']").all()
    classes = []
    
    for button in all_buttons:
        button_id = button.get_attribute("id")
        if not button_id:
            continue
        parts = button_id.replace("book-button-", "").split("-")
        if len(parts) < 5:
            continue
        
        class_type = parts[0].capitalize()
        date_str = f"{parts[1]}-{parts[2]}-{parts[3]}"
        time_24h = parts[4]
        
        try:
            class_date = datetime.strptime(date_str, "%Y-%m-%d")
            day_display = class_date.strftime("%a, %b %d")
            hour = int(time_24h[:2])
            time_display = f"{hour % 12 or 12}:00 {'PM' if hour >= 12 else 'AM'}"
        except:
            continue
        
        button_text = button.inner_text().strip()
        
        classes.append({
            "id": button_id,
            "class": class_type,
            "date": day_display,
            "time": time_display,
            "status": button_text,
            "button": button
        })
    
    return classes

# ==================== DISPLAY MENU ====================
def display_classes(classes):
    """Display numbered list of classes."""
    print("\n" + "=" * 60)
    print("📋 AVAILABLE CLASSES")
    print("=" * 60)
    
    bookable = []
    for i, c in enumerate(classes):
        if c["status"] in ["Book Class", "Join Waitlist"]:
            bookable.append(c)
    
    if not bookable:
        print("No classes available to book!")
        return []
    
    for i, c in enumerate(bookable, 1):
        icon = "✅" if c["status"] == "Book Class" else "⏳"
        print(f"  {i}. {icon} {c['date']} | {c['time']} | {c['class']} ({c['status']})")
    
    print("=" * 60)
    return bookable

# ==================== INTERACTIVE BOOKING ====================
def interactive_booking(page, classes):
    """Let user choose which classes to book."""
    bookable = display_classes(classes)
    
    if not bookable:
        return []
    
    print("\nEnter class numbers to book (comma-separated), or 'all' for all, or 'q' to quit:")
    choice = input(">>> ").strip().lower()
    
    if choice == 'q':
        return []
    
    if choice == 'all':
        selected = list(range(len(bookable)))
    else:
        try:
            selected = [int(x.strip()) - 1 for x in choice.split(",")]
        except:
            print("Invalid input!")
            return []
    
    booked = []
    for idx in selected:
        if 0 <= idx < len(bookable):
            c = bookable[idx]
            try:
                def do_book():
                    c["button"].click()
                    page.wait_for_timeout(500)
                retry(do_book, description=f"Book {c['class']}")
                action = "Joined waitlist" if c["status"] == "Join Waitlist" else "Booked"
                print(f"✓ {action}: {c['class']} on {c['date']} at {c['time']}")
                booked.append(c)
            except Exception as e:
                print(f"❌ Failed: {c['class']} - {e}")
    
    return booked

# ==================== VIEW MY BOOKINGS ====================
def view_my_bookings(page):
    """Show current bookings."""
    page.goto(BOOKINGS_URL)
    page.wait_for_timeout(2000)
    
    print("\n" + "=" * 60)
    print("📌 YOUR BOOKINGS")
    print("=" * 60)
    
    body_text = page.locator("body").inner_text()
    if "No bookings" in body_text or "empty" in body_text.lower():
        print("  No bookings yet!")
    else:
        lines = body_text.split("\n")
        for line in lines:
            line = line.strip()
            if any(x in line for x in ["Class", "Yoga", "Spin", "HIIT", "Waitlist"]):
                if len(line) > 5 and len(line) < 100:
                    print(f"  • {line}")
    print("=" * 60)

# ==================== MAIN MENU ====================
def main_menu(page):
    """Main interactive menu."""
    while True:
        print("\n" + "=" * 40)
        print("🏋️ GYM BOOKING BOT - MENU")
        print("=" * 40)
        print("  1. View & Book Classes")
        print("  2. View My Bookings")
        print("  3. Exit")
        print("=" * 40)
        
        choice = input("Choose option (1-3): ").strip()
        
        if choice == "1":
            classes = get_all_classes(page)
            interactive_booking(page, classes)
        elif choice == "2":
            view_my_bookings(page)
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid choice!")

# ==================== MAIN ====================
def main():
    print("🏋️ Starting Gym Automation Bot...")
    
    with sync_playwright() as p:
        os.makedirs(STORAGE_DIR, exist_ok=True)
        context = p.chromium.launch_persistent_context(
            user_data_dir=STORAGE_DIR,
            headless=False,
        )
        page = context.new_page()
        
        try:
            login(page)
            main_menu(page)
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()
        finally:
            context.close()

if __name__ == "__main__":
    main()
