from selenium import webdriver
from selenium.webdriver.common.by import By

# Keep the browser open if needed, but usually for scraping we close it
# items = {}

driver = webdriver.Chrome()

try:
    print("Navigating to python.org...")
    driver.get("https://www.python.org/")

    # Locate the Upcoming Events section
    # Strategy: Find the 'Upcoming Events' header, go up to its parent container, 
    # then find the list items usually located in a 'ul' with class 'menu'
    # This XPATH finds the H2 with specific text, goes to parent, then finds li inside ul
    # Updated XPath to use '.' to match text within the h2 even if it has nested tags
    # And navigating to the parent 'div' then to the 'ul' and 'li'
    upcoming_events_items = driver.find_elements(By.XPATH, "//div[contains(@class, 'event-widget')]//h2[contains(., 'Upcoming Events')]/parent::*//ul/li")

    print(f"Found {len(upcoming_events_items)} upcoming events.")

    events_list = []

    for item in upcoming_events_items:
        # Extract the time element
        time_element = item.find_element(By.TAG_NAME, "time")
        # Get the full ISO datetime string (e.g., 2026-01-27T17:00:00+00:00)
        dt_string = time_element.get_attribute("datetime")
        
        # Extract the event name from the anchor tag
        event_link = item.find_element(By.TAG_NAME, "a")
        event_name = event_link.text

        # Format the data
        events_list.append(f"Time: {dt_string} | Event: {event_name}")

    # Write to file
    output_file = "upcoming_events.txt"
    with open(output_file, "w", encoding="utf-8") as file:
        for entry in events_list:
            file.write(entry + "\n")
            
    print(f"Done! Saved data to {output_file}")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    driver.quit()
