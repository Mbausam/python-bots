from selenium import webdriver
from selenium.webdriver.common.by import By

# Keep the browser open after script finishes
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)

driver.get("https://en.wikipedia.org/wiki/Main_Page")

# 1. Scrape Article Count
try:
    article_count = driver.find_element(By.CSS_SELECTOR, "#articlecount")
    # The text is something like "278,927 active editors 7,127,251 articles in English"
    # We want to split by "articles" and take the last word of the preceding part
    # Or simpler: looks like the number is always the one just before "articles"
    text = article_count.text
    if "articles" in text:
        # Split by "articles" -> ["... 7,127,251 ", " in English"]
        # Then take the last part of the first element -> "7,127,251"
        count = text.split("articles")[0].split()[-1]
        print(f"Article Count: {count}")
    else:
        print(f"Article Count Text: {text}")
except Exception as e:
    print(f"Could not find article count: {e}")

# 2. Scrape Featured Article
try:
    featured_article = driver.find_element(By.CSS_SELECTOR, "#mp-tfa b > a")
    print(f"Featured Article: {featured_article.text}")
except Exception as e:
    print(f"Could not find featured article: {e}")

# 3. Scrape 'In the news'
print("\nIn the News:")
try:
    # Use find_element to find the FIRST ul inside #mp-itn, which is usually the headlines
    # find_elements (plural) would return all uls (headlines, ongoing, recent deaths, footer)
    news_list = driver.find_element(By.CSS_SELECTOR, "#mp-itn ul")
    news_items = news_list.find_elements(By.TAG_NAME, "li")
    
    for item in news_items:
        print(f"- {item.text}")
except Exception as e:
    print(f"Could not find news items: {e}")
