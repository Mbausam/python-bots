"""
Jumia Price Tracker - Email Alert Bot
Monitors product prices on Jumia and sends email alerts when price drops below target.
"""
import requests
from bs4 import BeautifulSoup
import smtplib
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '.env'))

MY_EMAIL = os.getenv("SMTP_EMAIL")
MY_PASSWORD = os.getenv("SMTP_PASSWORD")
TARGET_EMAILS = [e.strip() for e in os.getenv("TARGET_EMAILS", "").split(",") if e.strip()]

if not MY_EMAIL or not MY_PASSWORD:
    print("❌ Error: SMTP_EMAIL and SMTP_PASSWORD must be set in .env file")
    print("   Copy .env.example to .env and fill in your credentials")
    exit(1)

if not TARGET_EMAILS:
    print("⚠️ Warning: No TARGET_EMAILS set in .env, using default")
    TARGET_EMAILS = [MY_EMAIL]

# Product Details
PRODUCT_URL = "https://www.jumia.co.ke/refurbished-thinkpad-x130e-amd-4gb-320gb-11.6-radeon-graphics-wifi-hdmi-camera-black-lenovo-mpg400421.html"
TARGET_PRICE = 10000

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

def check_price():
    try:
        response = requests.get(PRODUCT_URL, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, "html.parser")
        
        price_tag = soup.select_one("span.-b.-fs24")
        
        if not price_tag:
            print("Error: Price tag not found on the page.")
            return

        price_text = price_tag.get_text()
        print(f"Found price text: {price_text}")
        
        # Clean the price text (remove "KSh " and ",")
        price_without_currency = price_text.replace("KSh", "").replace(",", "").strip()
        price_as_float = float(price_without_currency)
        
        print(f"Current Price: {price_as_float}")
        
        if price_as_float < TARGET_PRICE:
            send_email(price_as_float)
        else:
            print("Price is not low enough yet.")
            
    except Exception as e:
        print(f"An error occurred: {e}")

def send_email(price):
    msg_subject = "Refurbished Laptop Price Alert!"
    
    msg_body = f"""\
Subject: {msg_subject}
Content-Type: text/html

<html>
  <body>
    <h2 style="color: #f68b1e;">Jumia Price Alert!</h2>
    <p>The price for the <strong>Refurbished Thinkpad X130e</strong> has dropped!</p>
    <p style="font-size: 18px;">Current Price: <strong style="color: green;">KSh {price:,.2f}</strong></p>
    <p>Using our target of KSh {TARGET_PRICE}, this is a great deal.</p>
    <br>
    <a href="{PRODUCT_URL}" style="background-color: #f68b1e; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; font-weight: bold;">Buy Now on Jumia</a>
    <br><br>
    <p>Happy Shopping!</p>
  </body>
</html>
"""

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as connection:
            connection.starttls()
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            for email in TARGET_EMAILS:
                connection.sendmail(
                    from_addr=MY_EMAIL,
                    to_addrs=email,
                    msg=msg_body.encode('utf-8')
                )
                print(f"Email sent successfully to {email}")
    except Exception as e:
        print(f"Failed to send email: {e}")

if __name__ == "__main__":
    check_price()
