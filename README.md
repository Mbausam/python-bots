# 🤖 Python Bots

A collection of Python automation bots and web scrapers built with Selenium, Playwright, BeautifulSoup, and more.

## Bots

| Bot | Description | Tech |
|-----|-------------|------|
| [🎬 Movie Scraper](./movie-scraper/) | Scrapes top 100 movies of all time | BeautifulSoup |
| [🍪 Cookie Clicker Bot](./cookie-clicker-bot/) | Automates Cookie Clicker with smart buying strategy | Selenium |
| [🏋️ Gym Booking Bot](./gym-booking-bot/) | Interactive gym class booking automation | Playwright |
| [💰 Jumia Price Tracker](./jumia-price-tracker/) | Monitors product prices and sends email alerts | BeautifulSoup, SMTP |
| [📅 Events Scraper](./events-scraper/) | Scrapes upcoming events from python.org | Selenium |
| [✍️ Auto Signup Bot](./auto-signup-bot/) | Automates form filling and submission | Selenium |
| [📰 Wiki Scraper](./wiki-scraper/) | Scrapes data from Wikipedia's main page | Selenium |

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/Mbausam/python-bots.git
cd python-bots
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Install Playwright browsers (required for Gym Booking Bot)
```bash
playwright install chromium
```

### 4. Configure environment variables
```bash
cp .env.example .env
# Edit .env with your actual credentials
```

## Requirements

- Python 3.8+
- Chrome browser (for Selenium-based bots)
- See `requirements.txt` for Python packages

## License

MIT
