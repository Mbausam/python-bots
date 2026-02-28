# 🍪 Cookie Clicker Bot

An automated Cookie Clicker player that uses a smart buying strategy to maximize cookies per second.

## Strategy
- **Always buys upgrades** when available (high priority)
- **Saves for the most expensive unlocked building** rather than spamming cheap ones
- Runs for 5 minutes, then reports final CPS

## How It Works
- Opens Cookie Clicker in a Chrome browser via Selenium
- Clicks the big cookie in a tight loop
- Checks for purchasable upgrades and buildings every second

## Usage
```bash
python cookie_bot.py
```

## Dependencies
- `selenium`
- Chrome browser + ChromeDriver
