from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import subprocess
import shutil
import platform

SENDER = "your_professor@university_name.edu"
SEARCH_QUERY = f'from:"{SENDER}" isread:no'
OUTLOOK_URL = "https://outlook.office.com/mail/inbox"
triggered_emails = set()

def play_alarm(file_path):
    system = platform.system()

    if system == "Darwin":
        subprocess.Popen(["afplay", file_path])

    elif system == "Linux":
        if shutil.which("paplay"):
            subprocess.Popen(["paplay", file_path])
        elif shutil.which("aplay"):
            subprocess.Popen(["aplay", file_path])
        else:
            print("No audio player found.")
    else:
        print("Unsupported OS.")

def make_driver():
    options = webdriver.ChromeOptions()
    return webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

def get_unread_emails(driver):
    search_box = driver.find_element(By.XPATH, "//input[contains(@aria-label,'Search')]")
    search_box.clear()
    search_box.send_keys(SEARCH_QUERY)
    search_box.send_keys(Keys.ENTER)
    time.sleep(4)

    unread_selector = (
        "//div[@role='option' and @aria-selected='false' and "
        "contains(@aria-label,'Unread')]"
    )
    return driver.find_elements(By.XPATH, unread_selector)

def main():
    driver = make_driver()
    driver.get(OUTLOOK_URL)

    print("Log in to Outlook, then press Enter.")
    input()

    print("Monitoring outlook every 120 seconds...")

    while True:
        unread_items = get_unread_emails(driver)

        for item in unread_items:
            email_id = item.get_attribute("aria-label")

            if email_id not in triggered_emails:
                print("New unread email detected. Playing alarm.")
                play_alarm("alarm.wav")
                triggered_emails.add(email_id)

        time.sleep(120)

if __name__ == "__main__":
    main()
