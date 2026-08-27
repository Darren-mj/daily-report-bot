import pyautogui
import pyperclip
import time
import re
from datetime import datetime

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

# -----------------------------
# SAFETY DELAY
# -----------------------------
print("Bot starting in 5 seconds...")
time.sleep(5)

# -----------------------------
# OPEN CHROME
# -----------------------------
pyautogui.hotkey("win", "r")
time.sleep(1)

pyautogui.write("chrome")
time.sleep(1)

pyautogui.press("enter")
time.sleep(3)

# -----------------------------
# OPEN GROWW
# -----------------------------
pyautogui.hotkey("ctrl", "l")
time.sleep(1)

pyautogui.write(
    "https://groww.in/share-market-today",
    interval=0.03
)

pyautogui.press("enter")
time.sleep(8)

# -----------------------------
# SEARCH HDFC BANK
# -----------------------------
pyautogui.click(1022, 148)
time.sleep(2)

pyautogui.click(632, 283)
time.sleep(1)

pyautogui.write(
    "HDFC Bank Ltd",
    interval=0.05
)

time.sleep(2)

pyautogui.click(474, 382)
time.sleep(6)

# -----------------------------
# COPY PAGE CONTENT
# -----------------------------
pyautogui.hotkey("ctrl", "a")
time.sleep(1)

pyautogui.hotkey("ctrl", "c")
time.sleep(2)

page_text = pyperclip.paste()

# -----------------------------
# EXTRACT PRICE
# -----------------------------
price_match = re.search(
    r"₹\s?([\d,]+\.\d+)",
    page_text
)

if price_match:
    stock_price = "₹" + price_match.group(1)
else:
    stock_price = "PRICE NOT FOUND"

print("Stock Price:", stock_price)

# -----------------------------
# OPEN WPS
# -----------------------------
pyautogui.hotkey("win", "r")
time.sleep(2)

pyautogui.write("wps")
time.sleep(1)

pyautogui.press("enter")

# Allow WPS to load
time.sleep(10)

# -----------------------------
# OPEN SHEETS
# -----------------------------
pyautogui.click(34, 391)
time.sleep(5)

# Blank Workbook
pyautogui.click(165, 150)
time.sleep(5)

# -----------------------------
# CLICK A1
# -----------------------------
pyautogui.click(72, 232)

# -----------------------------
# DATA
# -----------------------------
current_datetime = datetime.now().strftime(
    "%Y-%m-%d %H:%M:%S"
)

comment = "HDFC Bank daily stock prices"

# Headers
sheet_data = (
    f"Date & Time\tStock Price\tComment\n"
    f"{current_datetime}\t{stock_price}\t{comment}"
)

pyperclip.copy(sheet_data)

pyautogui.hotkey("ctrl", "v")
time.sleep(2)

# -----------------------------
# SAVE FILE
# -----------------------------
import os

project_folder = os.path.dirname(os.path.abspath(__file__))

filename = os.path.join(
    project_folder,
    f"daily_report_{datetime.now().strftime('%Y-%m-%d')}.xlsx"
)
pyautogui.hotkey("ctrl", "s")
time.sleep(5)

pyautogui.write(filename)
time.sleep(2)

pyautogui.press("enter")

time.sleep(5)

# -----------------------------
# SCREENSHOT
# -----------------------------
import os

project_folder = os.path.dirname(os.path.abspath(__file__))

screenshot_path = os.path.join(
    project_folder,
    f"daily_report_{datetime.now().strftime('%Y-%m-%d')}.png"
)
time.sleep(2)
pyautogui.screenshot(screenshot_path)


print("\nAssignment completed successfully!")
print("Excel File:", filename)
print("Screenshot:", screenshot_path)