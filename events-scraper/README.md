# 📅 Events Scraper

Scrapes upcoming events from the official Python website and saves them to a text file.

## How It Works
- Navigates to python.org using Selenium
- Locates the "Upcoming Events" widget
- Extracts event names and dates
- Saves results to `upcoming_events.txt`

## Usage
```bash
python scrape_upcoming_events.py
```

## Dependencies
- `selenium`
- Chrome browser + ChromeDriver
