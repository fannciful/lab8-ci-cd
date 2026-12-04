import os
import shutil
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def before_scenario(context, scenario):
    options = Options()
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--window-size=1920,1080')
    binary = shutil.which('chromium')
    if binary:
        options.binary_location = binary
    driver_path = shutil.which('chromedriver')
    context.driver = webdriver.Chrome(service=Service(driver_path), options=options) if driver_path else webdriver.Chrome(options=options)
    context.driver.set_page_load_timeout(45)


def after_scenario(context, scenario):
    if getattr(context, 'driver', None):
        try:
            allure.attach(context.driver.get_screenshot_as_png(), name=scenario.name, attachment_type=allure.attachment_type.PNG)
        finally:
            context.driver.quit()
