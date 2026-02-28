# 🏋️ Gym Booking Bot

Interactive gym class booking automation for Snack & Lift Gym, built with Playwright.

## Features
- Auto login / registration
- Browse available classes with a nice CLI menu
- Book individual classes or all at once
- View your current bookings
- Persistent browser session (stays logged in)

## Setup
1. Copy `.env.example` to `.env` in the project root and fill in:
   ```
   GYM_EMAIL=your_email@example.com
   GYM_PASSWORD=your_password
   GYM_ACCOUNT_NAME=YourName
   ```
2. Install Playwright browsers:
   ```bash
   playwright install chromium
   ```

## Usage
```bash
python gym_automation.py
```

## Dependencies
- `playwright`
- `python-dotenv`
