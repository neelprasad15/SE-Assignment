import os
import time
import pyautogui

from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment


# --------------------------------
# 1. Configuration
# --------------------------------

today = datetime.now()

date_string = today.strftime("%Y-%m-%d")
date_time = today.strftime("%d-%m-%Y %I:%M %p")

output_folder = Path.cwd() / "Daily_Reports"
output_folder.mkdir(exist_ok=True)

excel_file = output_folder / f"daily_report_{date_string}.xlsx"
screenshot_file = output_folder / f"daily_report_screenshot_{date_string}.png"


# --------------------------------
# 2. Open Chrome
# --------------------------------

print("Opening Google Chrome...")

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:

    # --------------------------------
    # 3. Open Weather Website
    # --------------------------------

    print("Opening weather website...")

    driver.get("https://wttr.in/Chennai?format=3")

    time.sleep(5)

    # Fetch weather information by using CSS selector CLASS_NAME
    weather_data = driver.find_element(
        By.CLASS_NAME, "term-container"
    ).text.strip()

    print("Fetched Information:", weather_data)

finally:

    driver.quit()


# --------------------------------
# 4. Generate Comment
# --------------------------------

comment = "Check current weather before planning outdoor activities."


# --------------------------------
# 5. Create Excel Workbook
# --------------------------------

print("Creating Excel report...")

workbook = Workbook()

sheet = workbook.active
sheet.title = "Daily Report"

# Header
headers = ["Date & Time", "Fetched Data", "Comment"]

sheet.append(headers)

# Data row
sheet.append([
    date_time,
    weather_data,
    comment
])

# Format header
for cell in sheet[1]:

    cell.font = Font(
        bold=True,
        color="FFFFFF"
    )

    cell.fill = PatternFill(
        start_color="4472C4",
        end_color="4472C4",
        fill_type="solid"
    )

    cell.alignment = Alignment(
        horizontal="center"
    )


# # Adjust column widths
sheet.column_dimensions["A"].width = 25
sheet.column_dimensions["B"].width = 35
sheet.column_dimensions["C"].width = 65

# Save Excel file
workbook.save(excel_file)

print(f"Excel file saved: {excel_file}")


# --------------------------------
# 6. Open Excel File
# --------------------------------

print("Opening Excel file...")

os.startfile(excel_file)

# Wait for Excel to load
time.sleep(10)


# --------------------------------
# 7. Take Screenshot
# --------------------------------

print("Taking screenshot...")

pyautogui.screenshot().save(screenshot_file)

print(f"Screenshot saved: {screenshot_file}")


# --------------------------------
# 8. Completion
# --------------------------------

print("\nAutomation completed successfully!")

print("Excel File:", excel_file)
print("Screenshot:", screenshot_file)