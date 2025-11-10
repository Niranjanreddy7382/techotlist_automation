
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pytest

from utilities.log import *

logger = setup_logger()


def test_dashboard(recruiter_setup):
    all_time1 = "Yearly"
    all_time2 = "Monthly"
    all_time3 = "Weekly"
    all_time4 = "Today"
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Scrolling down the page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down and read the content")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(10)
    logger.info(f"Selecting the {all_time1} from drop down")
    all_time = driver.find_elements(By.XPATH, "//select[@id='yearchart']")
    select = Select(all_time[0])
    select.select_by_visible_text(all_time1)
    time.sleep(5)
    logger.info(f"Selected element from Dropdown:{all_time2}")
    select = Select(all_time[0])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time3}")
    select = Select(all_time[0])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time4}")
    select = Select(all_time[0])
    select.select_by_visible_text(all_time4)
    time.sleep(10)
    # jobs graph
    logger.info(f"Selected element from Dropdown:{all_time1}")
    select = Select(all_time[1])
    select.select_by_visible_text(all_time1)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time2}")
    select = Select(all_time[1])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time3}")
    select = Select(all_time[1])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time4}")
    select = Select(all_time[1])
    select.select_by_visible_text(all_time4)
    time.sleep(3)
    # applicants by state
    logger.info(f"Selected element from Dropdown:{all_time1}")
    select = Select(all_time[2])
    select.select_by_visible_text(all_time1)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time2}")
    select = Select(all_time[2])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time3}")
    select = Select(all_time[2])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time4}")
    select = Select(all_time[2])
    select.select_by_visible_text(all_time4)
    time.sleep(3)
    #jobseekers by state
    logger.info(f"Selected element from Dropdown:{all_time1}")
    select = Select(all_time[3])
    select.select_by_visible_text(all_time1)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time2}")
    select = Select(all_time[3])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time3}")
    select = Select(all_time[3])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    logger.info(f"Selected element from Dropdown:{all_time4}")
    select = Select(all_time[3])
    select.select_by_visible_text(all_time4)
    time.sleep(5)

def test_dashboard_jobs(recruiter_setup):
    date_input = "Oct 22,2024-Oct 28,2024"
    contract_type = "C2H"
    Position_type = "Onsite"
    Status = "Active"
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking My job_link")
    dashboard_myjobs_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@routerlink='/my-jobs']"))
    )
    time.sleep(5)
    driver.execute_script("arguments[0].click();", dashboard_myjobs_link)
    logger.info(f"Successfully Clicked the My Jobs Link in Dashboard")
    time.sleep(5)
    logger.info(f"Scrolling down the jobs page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down the jobs page")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    logger.info(f"Clicking and verifying the pagination")
    for page_number in range(1, 13):
        page_button = driver.find_element(By.XPATH, f"//button[normalize-space()='{page_number}']")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button)
        time.sleep(3)
        driver.execute_script("arguments[0].click();", page_button)
        time.sleep(10)
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")  # Scroll to bottom
        time.sleep(1)
        driver.execute_script("window.scrollTo(0, 0);")  # Scroll back to top
        time.sleep(5)
        logger.info(f"Successfully CLicked and Verified the pagination")
    logger.info(f"Date Range: {date_input}")
    date_range_input = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, "//input[@role='combobox']"))
    )
    time.sleep(3)
    date_range_input.click()
    date_range_input.send_keys(date_input)
    time.sleep(10)
    logger.info(f"clicked the apply filters button")
    apply_filters_button = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters_button)
    time.sleep(5)
    logger.info(f"clicked the clear filters button")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    time.sleep(5)
    logger.info(f"clicked the confirm button to clear the filters")
    confirm_button = driver.find_element(By.XPATH,
                                         "//button[@type='button' and contains(@class, 'p-confirm-dialog-accept')]")
    driver.execute_script("arguments[0].click();", confirm_button)
    time.sleep(2)
    logger.info(f"Contract type selected : {contract_type}")
    dropdown = driver.find_element(By.XPATH, "//select[@id='contractType']")
    select = Select(dropdown)
    select.select_by_visible_text(contract_type)
    logger.info(f"clicked the apply filters button")
    apply_filters_button1 = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters_button1)
    logger.info(f"clicked the clear filters button")
    clear_button1 = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button1)
    time.sleep(3)
    confirm_button = driver.find_element(By.XPATH,
                                         "//button[@type='button' and contains(@class, 'p-confirm-dialog-accept')]")
    driver.execute_script("arguments[0].click();", confirm_button)
    time.sleep(5)
    logger.info(f"Position type: {Position_type}")
    position_type = driver.find_element(By.XPATH, "//select[@id='positionType']")
    select1 = Select(position_type)
    select1.select_by_visible_text(Position_type)
    time.sleep(10)
    logger.info(f"status: {Status}")
    status = driver.find_element(By.XPATH, "//select[@id='status']")
    select2 = Select(status)
    select2.select_by_visible_text(Status)
    logger.info(f"clicked the apply filters button")
    apply_filters_button2 = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters_button2)
    time.sleep(5)
    driver.back()

def test_dashboard_active_jobs(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking Active job links")
    active_jobs_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/my-jobs?status=Active']"))
    )
    time.sleep(5)
    driver.execute_script("arguments[0].click();", active_jobs_link)
    time.sleep(5)
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down and read the content")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    for page_numb in range(1, 10):
        page_button1 = driver.find_element(By.XPATH, f"//button[normalize-space()='{page_numb}']")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button1)
        time.sleep(3)
        driver.execute_script("arguments[0].click();", page_button1)
        time.sleep(5)
    driver.back()
    time.sleep(3)

def test_dashboard_job_views(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking job views link")
    job_views_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/job-views?status=Active']"))
    )
    time.sleep(5)
    driver.execute_script("arguments[0].click();", job_views_link)
    time.sleep(5)
    logger.info(f"Scrolling down the Job views page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down the Job views page")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    logger.info(f"Clicking and verifying the Job views pagination")
    for page_num1 in range(1, 14):
        page_button = driver.find_element(By.XPATH, f"//button[normalize-space()='{page_num1}']")
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button)
        time.sleep(3)
        driver.execute_script("arguments[0].click();", page_button)
        logger.info(f"Successfully Clicked and verified the Job views pagination")
        time.sleep(5)
    driver.back()
    time.sleep(5)


def test_dashboard_applicants(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking Applications Link")
    applications_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/applications']"))
    )
    time.sleep(5)
    driver.execute_script("arguments[0].click();", applications_link)
    logger.info(f"Successfully Clicked the Applications Link")
    time.sleep(15)
    logger.info(f"Scrolling down the Applications page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down the Applications list")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    logger.info(f"Clicking and verifying the applications list Pagination")
    for page_num3 in range(1, 5):
        # Re-find the element before interacting with it
        page_button3 = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, f"//button[normalize-space()='{page_num3}']"))
        )
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button3)
        time.sleep(3)
        driver.execute_script("arguments[0].click();", page_button3)
        logger.info(f"Successfully Clicked and verified the Applications list pagination")
        time.sleep(5)

    time.sleep(10)


def test_myjobs(recruiter_setup):
    date_input = "Oct 22,2024-Oct 28,2024"
    contract_type = "C2H"
    Position_type = "Onsite"
    Status = "Active"
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking My Jobs Link")
    myjobs_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Jobs']"))
    )
    myjobs_link.click()
    logger.info(f"Successfully clicked the My Jobs Link")
    time.sleep(5)
    #filters
    logger.info(f"Entered Date Range: {date_input}")
    date_range_input = WebDriverWait(driver,20).until(
        EC.presence_of_element_located((By.XPATH, "//input[@role='combobox']"))
    )
    date_range_input.click()
    date_range_input.send_keys(date_input)
    time.sleep(10)
    logger.info(f"clicking the apply filters button")
    apply_filters_button = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters_button)
    logger.info(f"Successfully Clicked the Apply filters Button")
    time.sleep(5)
    logger.info(f"Clicking the clear filters button")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully clicked the clear filters button")
    time.sleep(5)
    logger.info(f"Clicking the confirm button to clear the filters")
    confirm_button = driver.find_element(By.XPATH, "//button[@type='button' and contains(@class, 'p-confirm-dialog-accept')]")
    driver.execute_script("arguments[0].click();", confirm_button)
    logger.info(f"Successfully Clicked the confirm button and cleared the filters")
    time.sleep(2)
    logger.info(f"Contract type selected : {contract_type}")
    dropdown = driver.find_element(By.XPATH, "//select[@id='contractType']")
    select = Select(dropdown)
    select.select_by_visible_text(contract_type)
    logger.info(f"clicking the apply filters button")
    apply_filters_button1 = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters_button1)
    logger.info(f"Successfully clicked the Apply filters button")
    time.sleep(5)
    logger.info(f"clicking  the clear filters button")
    clear_button1 = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button1)
    logger.info(f"Successfully Clicked the Clear filters button")
    time.sleep(3)
    logger.info(f"Clicking the Confirm button to clear the filters")
    confirm_button = driver.find_element(By.XPATH,"//button[@type='button' and contains(@class, 'p-confirm-dialog-accept')]")
    driver.execute_script("arguments[0].click();", confirm_button)
    logger.info(f"Successfully clicked the Clear button and cleared the filters")
    time.sleep(5)
    logger.info(f"Position type: {Position_type}")
    position_type = driver.find_element(By.XPATH, "//select[@id='positionType']")
    select1 = Select(position_type)
    select1.select_by_visible_text(Position_type)
    time.sleep(10)
    logger.info(f"clicking the apply filters button")
    apply_filters_button1 = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters_button1)
    logger.info(f"Successfully clicked the Apply filters button")
    time.sleep(5)
    logger.info(f"clicking  the clear filters button")
    clear_button1 = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button1)
    logger.info(f"Successfully Clicked the Clear filters button")
    time.sleep(3)
    logger.info(f"Clicking the Confirm button to clear the filters")
    confirm_button = driver.find_element(By.XPATH,"//button[@type='button' and contains(@class, 'p-confirm-dialog-accept')]")
    driver.execute_script("arguments[0].click();", confirm_button)
    logger.info(f"Successfully clicked the Clear button and cleared the filters")
    time.sleep(5)
    logger.info(f"status: {Status}")
    status = driver.find_element(By.XPATH, "//select[@id='status']")
    select2 = Select(status)
    select2.select_by_visible_text(Status)
    logger.info(f"clicking the apply filters button")
    apply_filters_button2 = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters_button2)
    logger.info(f"Successfully Clicked the apply filtres button")
    time.sleep(5)
    logger.info(f"clicking  the clear filters button")
    clear_button1 = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button1)
    logger.info(f"Successfully Clicked the Clear filters button")
    time.sleep(3)
    logger.info(f"Clicking the Confirm button to clear the filters")
    confirm_button = driver.find_element(By.XPATH, "//button[@type='button' and contains(@class, 'p-confirm-dialog-accept')]")
    driver.execute_script("arguments[0].click();", confirm_button)
    logger.info(f"Successfully clicked the Clear button and cleared the filters")
    time.sleep(5)
    driver.back()

def test_post_a_job(recruiter_setup):
    job_type = "Onsite"
    job_title = "Quality Analyst"
    contract_type = "C2H"
    state = "New York"
    city = "Fishers Island"
    min_exp = "7"
    max_exp = "9"
    req_skills = "Selenium"
    jd = "This is a Quality Analyst position on Selenium with python."
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the My Jobs Link")
    myjobs_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Jobs']"))
    )
    myjobs_link.click()
    time.sleep(5)
    logger.info(f"Successfully clicked the My Jobs Link")
    logger.info(f"Clicking the Post a Job Button")
    post_a_job_button = driver.find_element(By.XPATH, "//button[normalize-space()='Post A Job']")
    driver.execute_script("arguments[0].scrollIntoView(true);", post_a_job_button)

    driver.execute_script("arguments[0].click();", post_a_job_button)
    logger.info(f"Successfully Clicked the Post a Job Button")
    time.sleep(5)
    logger.info(f"Selected Job Type:{job_type}")
    job_type_selection = driver.find_element(By.XPATH, "//select[@id='job_type']")
    select = Select(job_type_selection)
    select.select_by_visible_text(job_type)
    logger.info(f"Entered Job Title:{job_title}")
    job_title_input = driver.find_element(By.XPATH, "//input[@id='title']")
    job_title_input.send_keys(job_title)
    logger.info(f"Selected Contract Type:{contract_type}")
    contract_type_selection = driver.find_element(By.XPATH, "//select[@id='contract_type']")
    select = Select(contract_type_selection)
    select.select_by_visible_text(contract_type)
    logger.info(f"Selected state:{state}")
    state_selection = driver.find_element(By.XPATH, "//span[@aria-label='Select State']")
    actions = ActionChains(driver)
    actions.move_to_element(state_selection).click().perform()
    time.sleep(5)
    state_list = driver.find_element(By.XPATH, "//span[normalize-space()='New York']")
    actions = ActionChains(driver)
    actions.move_to_element(state_list).click().perform()
    time.sleep(5)
    logger.info(f"Selected city:{city}")
    city_selection = driver.find_element(By.XPATH, "//span[@aria-label='Select a City']")
    actions = ActionChains(driver)
    actions.move_to_element(city_selection).click().perform()
    time.sleep(5)
    city_list = driver.find_element(By.XPATH, "//span[@class='ng-star-inserted'][normalize-space()='Fishers Island']")
    actions = ActionChains(driver)
    actions.move_to_element(city_list).click().perform()
    time.sleep(3)
    logger.info(f"Entered Minimum Experience:{min_exp}")
    min_experience = driver.find_element(By.XPATH, "(//input[@id='experience_min'])[2]")
    min_experience.send_keys(min_exp)
    logger.info(f"Entered Maximum Experience:{max_exp}")
    max_experience = driver.find_element(By.XPATH, "(//input[@id='experience_max'])[2]")
    max_experience.send_keys(max_exp)
    logger.info(f"Entered Required Skills:{req_skills}")
    required_skills = driver.find_element(By.XPATH, "//input[@placeholder='Enter Skills']")
    required_skills.send_keys(req_skills)
    required_skills.send_keys(Keys.ENTER)
    logger.info(f"Entered Job Description:{jd}")
    job_description = driver.find_element(By.XPATH, "//div[@aria-label='Rich Text Editor. Editing area: main. Press Alt+0 for help.']")
    job_description.send_keys(jd)
    logger.info(f"Clicking the Save Button")
    save_button = driver.find_element(By.XPATH, "//button[normalize-space()='Save']")
    driver.execute_script("arguments[0].click();", save_button)
    logger.info(f"Successfully Clicked the Save Button")
    time.sleep(10)

def test_edit_action(recruiter_setup):
    company_name = "Parsipanny Technologies Pvt Ltd"
    openings = "5"
    min_rate = "40"
    max_rate = "50"
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the My Jobs Link")
    myjobs_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Jobs']"))
    )
    myjobs_link.click()
    logger.info(f"Successfully clicked the My Jobs Link")
    time.sleep(5)
    logger.info(f"Clicking the Edit Action")
    edit_action = driver.find_element(By.XPATH, "(//span[@class='hover-text'][normalize-space()='Edit'])[1]")
    actions = ActionChains(driver)
    actions.move_to_element(edit_action).click().perform()
    time.sleep(5)
    logger.info(f"Entered Company Name:{company_name}")
    comp_name = driver.find_element(By.XPATH, "//input[@id='company_name']")
    comp_name.send_keys(company_name)
    logger.info(f"Entered Number of Openings:{openings}")
    no_of_openings = driver.find_element(By.XPATH, "//input[@id='no_opening']")
    no_of_openings.send_keys(openings)
    logger.info(f"Entered Minimum rate per hour:{min_rate}")
    minimum_rate = driver.find_element(By.XPATH, "(//input[@id='experience_min'])[1]")
    minimum_rate.send_keys(min_rate)
    logger.info(f"Entered Maximum Rate per Hour:{max_rate}")
    maximum_rate = driver.find_element(By.XPATH, "(//input[@id='experience_max'])[1]")
    maximum_rate.send_keys(max_rate)
    logger.info(f"Clicking the Save Button")
    save_button = driver.find_element(By.XPATH, "//button[normalize-space()='Save']")
    driver.execute_script("arguments[0].click();", save_button)
    logger.info(f"Successfully Clicked the Save Button")
    time.sleep(10)

def test_copy_action(recruiter_setup):
    driver = recruiter_setup
    time.sleep(10)
    logger.info(f"Clicking the My Jobs Link")
    myjobs_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Jobs']"))
    )
    myjobs_link.click()
    logger.info(f"Successfully clicked the My Jobs Link")
    time.sleep(5)
    logger.info(f"Clicking the Copy Action")
    copy_action = driver.find_element(By.XPATH, "(//span[@class='hover-text'][normalize-space()='Copy'])[1]")
    actions = ActionChains(driver)
    actions.move_to_element(copy_action).click().perform()
    time.sleep(10)

def test_jobseekers(recruiter_setup):
    job_title = "Python Developer"
    skills = "python"
    experience = "8"
    Visa_status = "H1B"
    driver = recruiter_setup
    time.sleep(10)
    logger.info(f"clicking the jobseekers link")
    jobseekers_link = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Jobseekers']"))
    )
    jobseekers_link.click()
    time.sleep(15)
    logger.info(f"Entered job title: {job_title}")
    title_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='jobTitle']"))
    )
    title_input.send_keys(job_title)
    time.sleep(10)
    logger.info(f"Clicking the apply filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Clicking the Clear filters button")
    clear_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_btn)
    logger.info(f"Clicking the confirm button to clear the filters")
    confirm_clear_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='Yes']"))
    )
    actions = ActionChains(driver)
    actions.move_to_element(confirm_clear_btn).click().perform()
    time.sleep(3)
    logger.info(f"Entered skills: {skills}")
    skills_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter skills']"))
    )
    skills_input.send_keys(skills)
    skills_input.send_keys(Keys.ENTER)
    time.sleep(10)
    logger.info(f"Clicking the apply filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Clicking the Clear filters button")
    clear_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_btn)
    logger.info(f"Clicking the confirm button to clear the filters")
    confirm_clear_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='Yes']"))
    )
    actions = ActionChains(driver)
    actions.move_to_element(confirm_clear_btn).click().perform()
    time.sleep(10)
    logger.info(f"Entered Experience: {experience}")
    experience_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='experience']"))
    )
    experience_input.send_keys(experience)
    logger.info(f"Clicking the apply filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Clicking the Clear filters button")
    clear_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_btn)
    logger.info(f"Clicking the confirm button to clear the filters")
    confirm_clear_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='Yes']"))
    )
    actions = ActionChains(driver)
    actions.move_to_element(confirm_clear_btn).click().perform()
    time.sleep(10)
    logger.info(f"Selected Visa status : {Visa_status}")
    visa_status = driver.find_element(By.XPATH, "//select[@id='visaStatus']")
    select = Select(visa_status)
    select.select_by_visible_text(Visa_status)
    time.sleep(10)
    logger.info(f"Clicking the apply filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Clicking the Clear filters button")
    clear_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_btn)
    logger.info(f"Clicking the confirm button to clear the filters")
    confirm_clear_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='Yes']"))
    )
    actions = ActionChains(driver)
    actions.move_to_element(confirm_clear_btn).click().perform()
    time.sleep(10)
    logger.info(f"Clicking state dropdown to select state")
    location = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Select State']"))
    )
    actions = ActionChains(driver)
    actions.move_to_element(location).click().perform()
    logger.info(f"Selecting city from dropdown")
    location_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[@class='ng-star-inserted'][normalize-space()='Arkansas']"))
    )
    location_option.click()
    time.sleep(10)
    logger.info(f"Clicking the apply filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Clicking the Clear filters button")
    clear_btn = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_btn)
    logger.info(f"Clicking the confirm button to clear the filters")
    confirm_clear_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[normalize-space()='Yes']"))
    )
    actions = ActionChains(driver)
    actions.move_to_element(confirm_clear_btn).click().perform()
    time.sleep(15)
    logger.info(f"Clicking the Bookmarked Icon")
    book_mark = driver.find_element(By.XPATH, "(//*[name()='svg'][@class='feather feather-bookmark text-gray-400 cursor-pointer'])[1]")
    book_mark.click()
    time.sleep(5)
    logger.info(f"Successfully Clicked the Bookmark Icon")
    #view bookmarked candidates list
    logger.info(f"Clicking the Bookmarked Candidates list")
    bookmarked_candidates = driver.find_element(By.XPATH, "//button[normalize-space()='Show Bookmark Candidates']")
    driver.execute_script("arguments[0].click();", bookmarked_candidates)
    logger.info(f"Successfully Clicked the Bookmarked Candidates list")
    time.sleep(5)
    #resume download
    logger.info(f"Clicking the Resume Download Button")
    resume_download = driver.find_element(By.XPATH, "(//*[name()='svg'])[26]")
    resume_download.click()
    logger.info(f"Successfully Clicked the Resume Download Button")
    time.sleep(5)
    #resume view
    logger.info(f"Clicking the Resume View Action")
    resume_view = driver.find_element(By.XPATH, "(//*[name()='svg'])[27]")
    resume_view.click()
    logger.info(f"Successfully Clicked the Resume View Action")
    time.sleep(10)
    driver.back()

def test_candidate_view(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"clicking the jobseekers link")
    jobseekers_link = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Jobseekers']"))
    )
    jobseekers_link.click()
    time.sleep(15)
    logger.info(f"Scrolling down the candidate view page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down the candidate view page")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    logger.info(f"Clicking and verifying the Candidate view pagination")
    for page_num in range(1,5):
        page_button = driver.find_element(By.XPATH, f"//button[normalize-space()='{page_num}']")

        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button)
        driver.execute_script("arguments[0].click();", page_button)
        logger.info(f"Clicked and verified the candidate view pagination")
        time.sleep(5)


def test_prospects(recruiter_setup):
    company_name = "Bintech Group"
    role = "Accounts Manager"
    fname = "Niranjan"
    lname = "Reddy"
    mail = "vnr03021992+1122332211@gmail.com"
    jobtitle = "Sales"
    Role = "Recruiter"
    COMPANY_NAME = "Bintech Group"
    linkedin = "https://linkedin.com/in/valmeti-niranjan-273b45122"
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"CLicking the prospects link")
    prospects_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Prospects']"))
    )
    prospects_link.click()
    time.sleep(5)
    logger.info(f"Scrolling down the Prospects page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down the prospects page")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    logger.info(f"Clicking and verifying the prospects pagination")
    for page_num in range(1, 5):
        page_button = driver.find_element(By.XPATH, f"//button[normalize-space()='{page_num}']")

        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button)
        driver.execute_script("arguments[0].click();", page_button)
        logger.info(f"Clicked and verified the prospects pagination")
        time.sleep(5)
    #filters
    logger.info(f"Entered company name: {company_name}")
    company_name_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Search By Company Name']"))
    )
    company_name_input.send_keys(company_name)
    logger.info(f"Clicked the apply filters button")
    apply_filter = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filter)
    logger.info(f"Clicking the clear button")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully Clicked the clear button")
    time.sleep(5)
    logger.info(f"Selected role: {role}")
    role_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//select[@id='role']"))
    )
    time.sleep(5)
    select = Select(role_option)
    select.select_by_visible_text(role)
    logger.info(f"Clicked the apply filters button")
    apply_filter = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filter)
    time.sleep(5)
    #refferring prospect
    logger.info(f"Clicked the refer prospect button")
    refer_prospect = driver.find_element(By.XPATH, "//button[normalize-space()='Refer Prospect']")
    driver.execute_script("arguments[0].click();", refer_prospect)
    time.sleep(5)
    logger.info(f"Entered first name: {fname}")
    first_name = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='first_name']"))
    )
    first_name.send_keys(fname)
    logger.info(f"Entered last name: {lname}")
    last_name = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='last_name']"))
    )
    last_name.send_keys(lname)
    logger.info(f"Entered email: {mail}")
    mail_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='email']"))
    )
    mail_input.send_keys(mail)
    logger.info(f"Job Title: {jobtitle}")
    job_title = WebDriverWait(driver,10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='job_title']"))
    )
    job_title.send_keys(jobtitle)
    logger.info(f"Selected role: {Role}")
    option_role = driver.find_element(By.XPATH, "//div[@class='form-group']//select[@id='role']")
    select2 = Select(option_role)
    select2.select_by_visible_text(Role)
    logger.info(f"Entered company name: {COMPANY_NAME}")
    company_name = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='company_name']"))
    )
    company_name.send_keys(COMPANY_NAME)
    logger.info(f"Entered linkedin url: {linkedin}")
    linked_in = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//input[@id='linked_in_profile']"))
    )
    linked_in.send_keys(linkedin)
    logger.info(f"Clicking the save button")
    save_button = driver.find_element(By.XPATH, "//button[normalize-space()='Save']")
    driver.execute_script("arguments[0].click();", save_button)
    logger.info(f"Successfully Clicked the save button")
    time.sleep(10)
    driver.back()

def test_applications(recruiter_setup):
    date_range = "02/12/2025-02/13/2025"
    visa = "OPT"
    exp = "11"
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicked the Applications Link")
    applications_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Applications']"))
    )
    applications_link.click()
    logger.info(f"Clicked the applications button")
    logger.info(f"Scrolling down the Applications list page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down the Applications list page")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    logger.info(f"Clicking and verifying the Applications list pagination")
    for page_num in range(1, 3):
        page_button = driver.find_element(By.XPATH, f"//button[normalize-space()='{page_num}']")

        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button)
        driver.execute_script("arguments[0].click();", page_button)
        logger.info(f"Successfully clicked and verified the Applications list pagination")
    time.sleep(3)
    time.sleep(5)
    logger.info(f"Clicking the View Applicants")
    applicants_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "(//button[@aria-label='View job'][normalize-space()='View Applicants'])[1]"))
    )
    driver.execute_script("arguments[0].click();", applicants_button)
    logger.info(f"Successfully Clicked the View Applicants")
    time.sleep(10)
    #filters
    logger.info(f"Entered Date Range:{date_range}")
    date_range_input = driver.find_element(By.XPATH, "//input[@placeholder='Select Date Range']")
    date_range_input.send_keys(date_range)
    date_range_input.click()
    time.sleep(3)
    logger.info(f"Clicking the Apply Filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Successfully Clicked the Apply Filters")
    time.sleep(5)
    logger.info(f"Clicking the clear Button")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully Clicked the Clear Button")
    logger.info(f"Clicking the Yes in Dialog box")
    yes_button = driver.find_element(By.XPATH, "(//*[name()='svg'][@class='p-button-icon-left p-icon'])[2]")
    yes_button.click()
    logger.info(f"Successfully Clicked the Yes button in Dialog box")
    time.sleep(3)
    logger.info(f"Selected Candidate's visa status:{visa}")
    visa_status = driver.find_element(By.XPATH, "//select[@id='positionType']")
    select =Select(visa_status)
    select.select_by_visible_text(visa)
    time.sleep(3)
    logger.info(f"Clicking the Apply Filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Successfully Clicked the Apply Filters")
    time.sleep(2)
    logger.info(f"Clicking the clear Button")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully Clicked the Clear Button")
    logger.info(f"Clicking the Yes in Dialog box")
    yes_button = driver.find_element(By.XPATH, "(//*[name()='svg'][@class='p-button-icon-left p-icon'])[2]")
    yes_button.click()
    logger.info(f"Successfully Clicked the Yes button in Dialog box")
    time.sleep(3)
    logger.info(f"Entered Experience:{exp}")
    experience = driver.find_element(By.XPATH, "//input[@placeholder='Search With Experience']")
    experience.send_keys(exp)
    logger.info(f"Clicking the Apply Filters")
    apply_filters = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters)
    logger.info(f"Successfully Clicked the Apply Filters")
    time.sleep(2)
    logger.info(f"Clicking the clear Button")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully Clicked the Clear Button")
    logger.info(f"Clicking the Yes in Dialog box")
    yes_button = driver.find_element(By.XPATH, "(//*[name()='svg'][@class='p-button-icon-left p-icon'])[2]")
    yes_button.click()
    logger.info(f"Successfully Clicked the Yes button in Dialog box")
    time.sleep(3)
    #resume download
    logger.info(f"Clicking the resume download Action")
    resume_download = driver.find_element(By.XPATH, "(//*[name()='svg'])[10]")
    resume_download.click()
    logger.info(f"Successfully Clicked the Resume Download Action")
    time.sleep(5)
    logger.info(f"Clicking the Resume View Action")
    resume_view = driver.find_element(By.XPATH, "(//*[name()='svg'])[11]")
    resume_view.click()
    logger.info(f"Successfully Clicked the Resume View Action")
    time.sleep(5)

def test_job_views(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the Job Views Link")
    job_views_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Job Views']"))
    )
    job_views_link.click()
    logger.info(f"Successfully Clicked the Job Views Link")
    time.sleep(3)
    logger.info(f"Scrolling down the job views page")
    scroll_pause_time = 0.2
    scroll_height = driver.execute_script("return document.body.scrollHeight")
    current_position = 0
    while current_position < scroll_height:
        driver.execute_script(f"window.scrollTo(0, {current_position});")
        current_position += 10
        time.sleep(scroll_pause_time)
    logger.info(f"Successfully Scrolled down the job views page")
    logger.info(f"Scrolling to the Top of the webpage")
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(5)
    logger.info(f"Clicking and verifying the job views pagination")
    for page_num in range(1, 4):
        page_button = driver.find_element(By.XPATH, f"//button[normalize-space()='{page_num}']")

        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", page_button)
        driver.execute_script("arguments[0].click();", page_button)
        logger.info(f"Successfully clicked and verified the job views pagination")
    time.sleep(3)
    time.sleep(5)
    logger.info(f"Clicking the View Jobs Button")
    view_job_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(@class, 'bg-blue-600') and text()='View Job Views']"))
    )
    driver.execute_script("arguments[0].click();", view_job_button)
    logger.info(f"Successfully clicked the View Jobs Button")
    time.sleep(5)

def test_side_bar(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the side bar")
    side_bar_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@id='close-sidebar']"))
    )
    side_bar_link.click()
    logger.info(f"Successfully Clicked the Side Bar")
    time.sleep(5)


def test_sidebar_color(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the Image button to Change the color of the side bar")
    side_bar = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//img[@src='assets/images/show.png']"))
    )
    side_bar.click()
    logger.info(f"Successfully Clicked the Image Button")
    time.sleep(5)
    logger.info(f"Clicking the colored side bar option")
    colored_side_bar = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Colored Sidebar']"))
    )
    colored_side_bar.click()
    time.sleep(10)
    logger.info(f"Successfully Clicked the Colored side bar option")

def test_dark_side_bar(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the Image button to Change the color of the side bar")
    side_bar = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//img[@src='assets/images/show.png']"))
    )
    side_bar.click()
    logger.info(f"Successfully Clicked the Image Button")
    time.sleep(5)
    logger.info(f"Clicking the Dark side bar option")
    colored_side_bar = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "(//a[normalize-space()='Dark Sidebar'])[1]"))
    )
    colored_side_bar.click()
    time.sleep(10)
    logger.info(f"Successfully Clicked the Dark side bar option")

def test_notifications(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the Notifications Button")
    notifications_button = driver.find_element(By.XPATH, "//button[@data-dropdown-toggle='dropdown']")
    driver.execute_script("arguments[0].click();", notifications_button)
    logger.info(f"Successfully Clicked the Notifications Button")
    time.sleep(10)


def test_logout(recruiter_setup):
    driver = recruiter_setup
    time.sleep(5)
    logger.info(f"Clicking the Profile link to Logout")
    logout_link = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//li[3]//button[1]//span[1]"))
    )
    actions = ActionChains(driver)
    actions.move_to_element(logout_link).click().perform()
    logger.info(f"Successfully clicked the Profile Link to Logout")
    time.sleep(5)
    logger.info(f"Clicking the Logout Link")
    logout_link1 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Logout']"))
    )
    logout_link1.click()
    time.sleep(5)
    logger.info(f"Successfully Clicked the Logout Link")