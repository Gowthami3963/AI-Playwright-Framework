import os
BASE_URL = os.getenv('SAUCEDEMO_URL', 'https://www.saucedemo.com/')
USERNAME = os.getenv('SAUCEDEMO_USERNAME', 'standard_user')
PASSWORD = os.getenv('SAUCEDEMO_PASSWORD', 'secret_sauce')
BROWSER_CHANNEL = os.getenv('PLAYWRIGHT_CHANNEL', 'chrome')
HEADLESS = os.getenv('HEADLESS', '0') == '1'
SCREENSHOT_DIR = os.getenv('SCREENSHOT_DIR', 'artifacts/screenshots')
