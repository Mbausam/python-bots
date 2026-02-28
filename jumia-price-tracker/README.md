# 💰 Jumia Price Tracker

Monitors a product's price on Jumia Kenya and sends HTML email alerts when the price drops below your target.

## Features
- Scrapes current product price from Jumia
- Sends styled HTML email alerts via Gmail SMTP
- Supports multiple recipient emails
- Configurable target price

## Setup
1. Copy `.env.example` to `.env` in the project root and fill in:
   ```
   SMTP_EMAIL=your_email@gmail.com
   SMTP_PASSWORD=your_gmail_app_password
   TARGET_EMAILS=recipient1@example.com,recipient2@example.com
   ```
2. You'll need a [Gmail App Password](https://support.google.com/accounts/answer/185833) (not your regular password)

## Usage
```bash
python jumia.py
```

> **Tip:** Schedule this with cron or Task Scheduler to check prices automatically.

## Dependencies
- `requests`
- `beautifulsoup4`
- `python-dotenv`
