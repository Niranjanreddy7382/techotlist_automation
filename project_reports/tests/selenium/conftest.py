import shutil
from datetime import datetime

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
import time
from datetime import datetime
from pathlib import Path
import os
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pytest import hookimpl
import logging
from utilities.log import setup_logger


@pytest.fixture(scope="function")
def marketer_setup():
    global driver
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    driver = webdriver.Chrome(options=options)
    options.add_argument("--force-device-scale-factor=0.7")
    driver.maximize_window()
    logging.info("Window maximized")
    driver.get("https://stage.techotlist.com")
    logging.info("Navigated to the website")

    login_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Login']"))
    )
    driver.execute_script("arguments[0].click();", login_button)
    time.sleep(10)
    driver.find_element(By.XPATH, "//input[@id='LoginEmail']").send_keys("deepthi@techotlist.com")
    driver.find_element(By.XPATH, "//input[@id='LoginPassword']").send_keys("Techotlist123!")
    logging.info("Entered login credentials")
    sign_in_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@value='Login / Sign in']"))
    )
    sign_in_button.click()
    logging.info("Clicked the sign-in button")
    yield driver
    driver.quit()
    return driver

@pytest.fixture(scope="function")
def recruiter_setup(request):
    global driver
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    options.add_argument("--force-device-scale-factor=0.7")
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    driver = webdriver.Chrome(options=options)

    driver.get("https://stage.techotlist.com")
    driver.maximize_window()
    time.sleep(5)
    login_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Login']"))
    )
    driver.execute_script('arguments[0].click();', login_button)
    time.sleep(5)
    login_email_input = driver.find_element(By.XPATH, "//input[@id='LoginEmail']")
    login_email_input.send_keys("jen@bintechgroup.com")
    login_password = driver.find_element(By.XPATH, "//input[@id='LoginPassword']")
    login_password.send_keys("Welcome@123")
    sign_in_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@value='Login / Sign in']"))
    )
    driver.execute_script("arguments[0].click();", sign_in_button)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def admin_setup():
    global driver
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--disable-web-security")
    options.add_argument("--allow-running-insecure-content")
    options.add_argument("--force-device-scale-factor=0.7")
    driver = webdriver.Chrome(options=options)
    options.add_argument("--incognito")
    driver.get("https://stage.techotlist.com")
    driver.maximize_window()
    time.sleep(10)
    login_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Login']"))
    )
    time.sleep(10)
    driver.execute_script("arguments[0].click();", login_button)
    time.sleep(10)
    driver.find_element(By.XPATH, "//input[@id='LoginEmail']").send_keys("admin@techotlist.com")
    driver.find_element(By.XPATH, "//input[@id='LoginPassword']").send_keys("!1234@Admin!")
    sign_in_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@value='Login / Sign in']"))
    )
    time.sleep(10)
    driver.execute_script("arguments[0].click();", sign_in_button)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
    Extends the PyTest Plugin to take and embed a screenshot and log in the HTML report,
    whenever a test fails or is skipped, along with the date and time of the test execution.
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()

    # Ensure the 'extras' attribute is initialized
    extras = getattr(report, 'extras', [])

    # Capture the date and time for the test execution
    date_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Add the date and time to the extra data
    extras.append(pytest_html.extras.html(f'<div><b>Test Execution Time: </b>{date_time}</div>'))

    # Capture logs and format them as needed
    with open("automation.log", "r") as log_file:
        log_content = log_file.read()

    # Format the log content to display line by line
    log_html = "<pre>"  # Use <pre> tag to preserve formatting (line breaks, spaces)
    log_html += log_content.replace("\n", "<br>")  # Replace newlines with <br> for line-by-line in HTML
    log_html += "</pre>"

    # Add the formatted log HTML to the report
    extras.append(pytest_html.extras.html(f'<div><b>Captured Logs:</b></div>{log_html}'))

    # Assign the 'extras' attribute back to the report object
    report.extras = extras


def _capture_screenshot(name="screenshot"):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_name = f"{name}_{timestamp}.png"
    screenshots_dir = os.path.join(os.getcwd(), "screenshots")
    os.makedirs(screenshots_dir, exist_ok=True)
    screenshot_path = os.path.join(screenshots_dir, file_name)
    driver.save_screenshot(screenshot_path)
    return screenshot_path



