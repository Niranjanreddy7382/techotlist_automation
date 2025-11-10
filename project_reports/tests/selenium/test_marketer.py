import time
from re import search

from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from utilities.log import *

logger = setup_logger()

def test_dashboard(marketer_setup):
    all_time1 = "Yearly"
    all_time2 = "Monthly"
    all_time3 = "Weekly"
    all_time4 = "Today"
    driver = marketer_setup
    time.sleep(10)
    logger.info(f"Selecting the {all_time1} from drop down")
    all_time = driver.find_elements(By.XPATH, "//select[@id='yearchart']")
    select = Select(all_time[0])
    select.select_by_visible_text(all_time1)
    time.sleep(5)
    select = Select(all_time[0])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    select = Select(all_time[0])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    select = Select(all_time[0])
    select.select_by_visible_text(all_time4)
    time.sleep(10)
    #analysis graph
    select = Select(all_time[1])
    select.select_by_visible_text(all_time1)
    time.sleep(3)
    select = Select(all_time[1])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    select = Select(all_time[1])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    select = Select(all_time[1])
    select.select_by_visible_text(all_time4)
    time.sleep(3)
    #submissions by state
    select = Select(all_time[2])
    select.select_by_visible_text(all_time1)
    time.sleep(3)
    select = Select(all_time[2])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    select = Select(all_time[2])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    select = Select(all_time[2])
    select.select_by_visible_text(all_time4)
    time.sleep(3)
    #jobs by state
    select = Select(all_time[3])
    select.select_by_visible_text(all_time1)
    time.sleep(3)
    select = Select(all_time[3])
    select.select_by_visible_text(all_time2)
    time.sleep(3)
    select = Select(all_time[3])
    select.select_by_visible_text(all_time3)
    time.sleep(3)
    select = Select(all_time[3])
    select.select_by_visible_text(all_time4)
    time.sleep(10)
    hotlist_view_data = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@routerlink='/hotlist']"))
    )
    time.sleep(5)
    driver.execute_script("window.scrollTo(0, 0);", hotlist_view_data)
    driver.execute_script("arguments[0].click();", hotlist_view_data)
    time.sleep(10)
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
    #back to dashboard
    dashboard_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Dashboard']"))
    )
    time.sleep(5)
    driver.execute_script("arguments[0].click();", dashboard_link)
    time.sleep(3)
    #my submissions
    my_submissions_dashboard = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/submissions']"))
    )
    time.sleep(3)
    driver.execute_script("arguments[0].click();", my_submissions_dashboard)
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
    time.sleep(10)
    #back to dashboard
    dashboard_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Dashboard']"))
    )
    time.sleep(5)
    driver.execute_script("arguments[0].click();", dashboard_link)
    time.sleep(3)
    #interviews
    interviews_dashboard = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/interviews']"))
    )
    time.sleep(3)
    driver.execute_script("arguments[0].click();", interviews_dashboard)
    time.sleep(10)
    #back to dashboard
    dashboard_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Dashboard']"))
    )
    time.sleep(5)
    driver.execute_script("arguments[0].click();", dashboard_link)
    time.sleep(3)
    #placements
    placements_dashboard = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@href='/placements']"))
    )
    time.sleep(3)
    driver.execute_script("arguments[0].click();", placements_dashboard)
    time.sleep(10)







def test_hotlist(marketer_setup):
    fname = "Niranjan"
    lname = "Reddy"
    email = "vnr03021992+111123456@gmail.com"
    phone_number = "7382018893"
    job_title = "Python Developer"
    Experience = "4+"
    linkedin = "Niranjan Reddy Valmeti"
    pskills = "Python"
    sskills = "django"
    driver = marketer_setup
    time.sleep(5)
    my_hotlist_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Hotlist']"))
    )
    driver.execute_script("arguments[0].click();", my_hotlist_link)
    logger.info(f"Clicked My Hotlist")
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
    onboard_candidate_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Onboard New Candidate']"))
    )
    onboard_candidate_button.click()
    logger.info(f"On boarding a candidate")
    time.sleep(5)
    resume_upload = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//span[@class='p-ripple p-element p-button p-component "
                                                    "p-fileupload-choose']"))
    )
    resume_upload.click()
    file_input = driver.find_element(By.XPATH, "//input[@type='file']")
    file_path = "C:\\Users\\niran\\Downloads\\RESUME -Niranjan.v.pdf"
    file_input.send_keys(file_path)
    logger.info(f"Resume uploaded")
    logger.info(f"firstname: {fname}")
    driver.find_element(By.XPATH, "//input[@id='first_name']").send_keys(fname)
    logger.info(f"Lastname: {lname}")
    driver.find_element(By.XPATH, "//input[@id='last_name']").send_keys(lname)
    logger.info(f"Email : {email}")
    driver.find_element(By.XPATH, "//input[@id='email']").send_keys(email)
    time.sleep(5)
    element = driver.find_element(By.XPATH, "//div[@class='iti__selected-flag dropdown-toggle']")
    actions = ActionChains(driver)
    actions.move_to_element(element).click().perform()
    element1 = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//div[@class='iti__selected-flag dropdown-toggle']"))
    )
    element1.click()
    logger.info(f"Entered phone number : {phone_number}")
    driver.find_element(By.XPATH, "//input[@id='phone']").send_keys(phone_number)
    logger.info(f"Job Title : {job_title}")
    driver.find_element(By.XPATH, "//input[@id='job_title']").send_keys(job_title)
    logger.info(f"Entered experience: {Experience}")
    driver.find_element(By.XPATH, "//input[@id='experience']").send_keys(Experience)
    logger.info(f"Linked in: {linkedin}")
    driver.find_element(By.XPATH, "//input[@id='linkedin_link']").send_keys(linkedin)
    logger.info(f"Entered primary skills: {pskills}")
    skills = driver.find_element(By.XPATH, "//input[@class='p-element' and @placeholder='List the skills separated by commas, or press Enter after each skill.']")
    skills.send_keys(pskills)
    skills.send_keys(Keys.ENTER)
    skills.send_keys("Sql")
    skills.send_keys(Keys.ENTER)
    logger.info(f"Entered secondary skills: {sskills}")
    secondary_skills = driver.find_element(By.XPATH, "//input[@class='p-element' and @placeholder='List the skills separated by commas, or press Enter after each skill.']")
    secondary_skills.send_keys(sskills)
    secondary_skills.send_keys(Keys.ENTER)
    time.sleep(5)
    dropdown_state = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Select State']"))
    )
    dropdown_state.click()
    time.sleep(2)
    logger.info(f"selecting state")
    state_options = driver.find_element(By.XPATH, "//span[normalize-space()='New York']")
    actions = ActionChains(driver)
    actions.move_to_element(state_options).click().perform()
    time.sleep(10)
    visa_status = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Select your visa status']"))
    )
    visa_status.click()
    logger.info(f"selecting visa status")
    options_visa = driver.find_element(By.XPATH, "//span[text()='H1B']")
    actions = ActionChains(driver)
    actions.move_to_element(options_visa).click().perform()
    logger.info(f"Selecting job type from dropdown")
    job_type = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Select your preferred job type']"))
    )
    job_type.click()
    options_job = driver.find_element(By.XPATH, "//span[normalize-space()='Onsite']")
    actions = ActionChains(driver)
    actions.move_to_element(options_job).click().perform()
    logger.info(f"Selecting Qualification from dropdown")
    qualification = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[@aria-label='Select your highest level education']"))
    )
    qualification.click()
    qualification_options = driver.find_element(By.XPATH, "//span[normalize-space()='Bachelors']")
    actions = ActionChains(driver)
    actions.move_to_element(qualification_options).click().perform()
    save_button = driver.find_element(By.XPATH, "//button[normalize-space()='Save']")
    driver.execute_script("arguments[0].click();", save_button)
    time.sleep(10)
    #actions
    #transfer action

def test_hotlist_actions(marketer_setup):
    driver = marketer_setup
    time.sleep(5)
    my_hotlist_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Hotlist']"))
    )
    driver.execute_script("arguments[0].click();", my_hotlist_link)
    logger.info(f"Clicked My Hotlist")
    time.sleep(10)
    #actions-transfer
    logger.info(f"Clicking thr Transfer Action")
    transfer_action = driver.find_element(By.XPATH, "//tbody/tr[1]/td[6]/span[1]/span[1]//*[name()='svg']")
    actions = ActionChains(driver)
    actions.move_to_element(transfer_action).click().perform()
    logger.info(f"Successfully Clicked the Transfer Action")
    time.sleep(5)
    logger.info(f"Selecting Deepthi Y to transfer")
    drop_down = driver.find_element(By.XPATH, "//select[contains(@class, 'form-select')]")
    select = Select(drop_down)
    select.select_by_visible_text("Deepthi Y")
    time.sleep(3)
    logger.info(f"Clicking the Transfer Button")
    transfer_button =driver.find_element(By.XPATH, "//button[normalize-space()='Transfer']")
    driver.execute_script("arguments[0].click();", transfer_button)
    logger.info(f"Successfully Clicked the Transfer Button")
    time.sleep(10)
    #Edit_action
    #logger.info(f"Clicking the Edit action")
    #edit_action = driver.find_element(By.XPATH, "//tbody/tr[2]/td[6]/span[1]/span[2]//*[name()='svg']")
    #actions = ActionChains(driver)
    #actions.move_to_element(edit_action).click().perform()
    #logger.info(f"Successfully Clicked the Edit Action")
    #time.sleep(5)
    #delete_action
    logger.info(f"Clicking the Delete Action")
    delete_action = driver.find_element(By.XPATH, "//tbody/tr[1]/td[6]/span[1]/span[3]//*[name()='svg']")
    actions = ActionChains(driver)
    actions.move_to_element(delete_action).click().perform()
    logger.info(f"Successfully clicked the delete action")
    time.sleep(3)
    logger.info(f"Clicking the Yes in Dialog box")
    yes_option = driver.find_element(By.XPATH, "//span[normalize-space()='Yes']")
    actions = ActionChains(driver)
    actions.move_to_element(yes_option).click().perform()
    logger.info(f"Successfully clicked the Yes in Dialog box")
    time.sleep(10)


def test_my_benches(marketer_setup):
    bench_name = "Django Developer"
    description = "This is a Django Developer Bench."
    bench_assign = "Django Developer"
    driver = marketer_setup
    time.sleep(5)
    my_benches_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Benches']"))
    )
    my_benches_link.click()
    time.sleep(10)
    #search bench
    logger.info(f"Entered search input:Python Developer ")
    search_input = driver.find_element(By.XPATH, "//input[@id='job_title']")
    search_input.send_keys("Python Developer")
    time.sleep(3)
    logger.info(f"Clicking the search Button")
    search_button = driver.find_element(By.XPATH, "//button[normalize-space()='Search']")
    driver.execute_script("arguments[0].click();", search_button)
    logger.info(f"Successfully clicked the search button")
    time.sleep(10)
    logger.info(f"Clicking the View data Button")
    view_data = driver.find_element(By.XPATH, "//button[normalize-space()='View data']")
    driver.execute_script("arguments[0].click();", view_data)
    logger.info(f"Successfully clicked the view data button")
    time.sleep(3)
    logger.info(f"Clicking Assign a candidate to bench button")
    assign_candidate = driver.find_element(By.XPATH, "//button[normalize-space()='Assign Candidate to Bench']")
    driver.execute_script("arguments[0].click();", assign_candidate)
    logger.info(f"Successfully clicked the Assign candidate to Bench Button")
    time.sleep(3)
    logger.info(f"Selecting the candidate to assign to bench")
    selecting_candidate = driver.find_element(By.XPATH, "(//input[@type='checkbox'])[3]")
    time.sleep(3)
    selecting_candidate.click()
    time.sleep(5)
    logger.info(f'Clicking Assign selected to bench button')
    assign_button = driver.find_element(By.XPATH, "//button[normalize-space()='Assign Selected to Bench']")
    driver.execute_script("arguments[0].click();", assign_button)
    logger.info(f"Successfully Clicked the  Assign selected to bench button")
    time.sleep(5)
    logger.info(f"Clicking the close button")
    close_button = driver.find_element(By.XPATH, "(//*[name()='svg'][@class='p-icon p-sidebar-close-icon'])[1]")
    close_button.click()
    logger.info(f"Successfully clicked the Close Button")
    time.sleep(5)
    logger.info(f"Creating a New Bench")
    create_bench_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Create New bench']"))
    )
    create_bench_button.click()
    time.sleep(5)
    logger.info(f"bench name : {bench_name}")
    driver.find_element(By.XPATH, "//input[@id='bench_name']").send_keys(bench_name)
    logger.info(f"entered description : {description}")
    driver.find_element(By.XPATH, "//textarea[@id='description']").send_keys(description)
    create_button = driver.find_element(By.XPATH, "//button[normalize-space()='Create Bench']")
    driver.execute_script("arguments[0].click();", create_button)
    time.sleep(5)
    #deleting a bench
    logger.info(f"Clicking the Delete icon in the Bench List")
    delete_bench = driver.find_element(By.XPATH, "//div[3]//div[2]//span[1]//*[name()='svg']")
    delete_bench.click()
    logger.info(f"Successfully Clicked the Delete Icon in the Bench List")
    logger.info(f"Clicking Yes in dialog box")
    yes_button = driver.find_element(By.XPATH, "(//span[normalize-space()='Yes'])[1]")
    actions = ActionChains(driver)
    actions.move_to_element(yes_button).click().perform()
    logger.info(f"Successfully clicked the yes button in dialog box")
    time.sleep(5)
    #assigning candidate to another bench


def test_jobs(marketer_setup):
    jobtitle = "Python Developer"
    driver = marketer_setup
    time.sleep(15)
    logger.info(f"clicking jobs_link")
    jobs_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Jobs']"))
    )
    jobs_link.click()
    time.sleep(15)
    logger.info(f"Entered job_title: {jobtitle}")
    driver.find_element(By.XPATH, "//input[@id='job_title']").send_keys(jobtitle)
    logger.info(f"Selecting Publisher")
    publisher = driver.find_element(By.XPATH, "//span[@aria-label='Select a publisher']")
    actions = ActionChains(driver)
    actions.move_to_element(publisher).click().perform()
    logger.info(f"Sucessfully Clicked the Publisher")
    logger.info(f"Selecting Techotlist as Publisher")
    techotlist_publisher = driver.find_element(By.XPATH, "//span[normalize-space()='Techotlist']")
    actions = ActionChains(driver)
    actions.move_to_element(techotlist_publisher).click().perform()
    logger.info(f"Successfully Selected Techotlist as Publisher")
    time.sleep(5)
    logger.info(f"clicking the apply button")
    apply_button = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_button)
    time.sleep(3)
    logger.info(f"Clicking the Apply button ")
    apply_button1 = driver.find_element(By.XPATH, "//button[contains(@class, 'py-2 px-5') and contains(text(), 'Apply')]")
    driver.execute_script("arguments[0].click();", apply_button1)
    logger.info(f"Successfully Clicked the Apply button")
    time.sleep(10)
    logger.info(f"selecting checkbox")
    checkbox = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//td[@class='px-4 sm:px-6 py-4 whitespace-nowrap']//input[@type='checkbox']"))
    )
    driver.execute_script("arguments[0].scrollIntoView(true);", checkbox)  # Scroll to checkbox
    time.sleep(1)
    driver.execute_script("arguments[0].click();", checkbox)  # Use JavaScript click for the checkbox
    time.sleep(2)
    assert checkbox.is_selected(), "Checkbox is not selected"
    logger.info(f"clicking the Apply Now button")
    apply_btn = driver.find_element(By.XPATH, "//a[normalize-space()='Apply Now']")
    driver.execute_script("arguments[0].click();", apply_btn)
    time.sleep(10)
    #bookmarked jobs
    logger.info(f"Clicking the Bookmarked jobs button")
    bookmarked_jobs = driver.find_element(By.XPATH, "//button[normalize-space()='Bookmarked Jobs']")
    driver.execute_script("arguments[0].click();", bookmarked_jobs)
    logger.info(f"Successfully clicked the Bookmarked jobs button")
    time.sleep(5)
    logger.info(f"Clicking the Apply Button")
    apply_button = driver.find_element(By.XPATH, "//tbody/tr[14]/td[6]/button[1]")
    driver.execute_script("arguments[0].click();", apply_button)
    logger.info(f"Successfully clicked the apply button")
    time.sleep(5)
    logger.info(f"Clicking th check box")
    check_box1 = driver.find_element(By.XPATH, "//body[1]/app-root[1]/app-search-jobs[1]/p-sidebar[2]/div[1]/div[2]/div[1]/div[1]/div[2]/div[2]/div[1]/div[1]/table[1]/tbody[1]/tr[2]/td[1]/input[1]")
    driver.execute_script("arguments[0].scrollIntoView(true);", check_box1)  # Scroll to checkbox
    time.sleep(1)
    driver.execute_script("arguments[0].click();", check_box1)
    time.sleep(5)
    logger.info(f"Clicking the Apply Button")
    apply_button = driver.find_element(By.XPATH, "//a[normalize-space()='Apply Now']")
    driver.execute_script("arguments[0].click();", apply_button)
    logger.info(f"Successfully clicked the apply button")
    time.sleep(5)


#prospects
def test_prospects(marketer_setup):
    fname = "Niranjan"
    lname = "Reddy"
    input_email = "vnr03021992+1234@gmail.com"
    job_title = "Sales"
    company_name = "Bintech Group"
    linkedin = "https://linkedin.com/in/niranjan-reddy-valmeti-a4365431b"
    comp_name = "Bintech Group"
    role = "Recruiter"
    driver = marketer_setup
    time.sleep(5)
    logger.info(f"clicking prospects_link")
    prospects_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Prospects']"))
    )
    driver.execute_script("arguments[0].click();", prospects_link)
    time.sleep(10)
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
    logger.info(f"clicking refer_prospect")
    refer_prospect_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Refer Prospect']"))
    )
    driver.execute_script("arguments[0].click();", refer_prospect_button)
    time.sleep(5)
    logger.info(f"entered first name: {fname}")
    driver.find_element(By.XPATH, "//input[@id='first_name']").send_keys(fname)
    logger.info(f"entered last name : {lname}")
    driver.find_element(By.XPATH, "//input[@id='last_name']").send_keys(lname)
    logger.info(f"entered email : {input_email}")
    driver.find_element(By.XPATH, "//input[@id='email']").send_keys(input_email)
    logger.info(f"entered job title : {job_title}")
    driver.find_element(By.XPATH, "//input[@id='job_title']").send_keys(job_title)
    logger.info(f"selecting the role: Bench Sales")
    element = driver.find_element(By.XPATH, "//div[@class='form-group']//select[@id='role']")
    select = Select(element)
    select.select_by_visible_text("Recruiter")
    logger.info(f"entered company name : {company_name}")
    driver.find_element(By.XPATH, "//input[@id='company_name']").send_keys(company_name)
    logger.info(f"Entered linked in profile: {linkedin}")
    driver.find_element(By.XPATH, "//input[@id='linked_in_profile']").send_keys(linkedin)
    logger.info(f"clicking the save button")
    save_button = driver.find_element(By.XPATH, "//button[normalize-space()='Save']")
    driver.execute_script("arguments[0].click();", save_button)
    time.sleep(10)
    logger.info(f"Entered Company name:{comp_name}")
    company_name_input = driver.find_element(By.XPATH, "//input[@placeholder='Search By Company Name']")
    company_name_input.send_keys(comp_name)
    logger.info(f"Clicking the Apply Filters Button")
    apply_filters1 = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters1)
    logger.info(f"Successfully clicked the Apply filters button")
    time.sleep(10)
    logger.info(f"Clicking the clear button ")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully clicked the clear button and cleared the company name filter")
    time.sleep(10)
    logger.info(f"Selectec Role:{role}")
    role1 = driver.find_element(By.XPATH, "//select[@id='role']")
    select = Select(role1)
    select.select_by_visible_text(role)
    time.sleep(10)
    logger.info(f"Clicking the Apply Filters Button")
    apply_filters1 = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_filters1)
    logger.info(f"Successfully clicked the Apply filters button")
    logger.info(f"Clicking the clear button ")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully clicked the clear button and cleared the company name filter")
    time.sleep(10)
    #automating pagination
    logger.info(f"Clicking the second page in prospects")
    second_page = driver.find_element(By.XPATH, "//button[normalize-space()='2']")
    driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", second_page)
    driver.execute_script("arguments[0].click();", second_page)
    logger.info(f"Successfully clicked the second page in prospects")
    time.sleep(5)

def test_submissions(marketer_setup):
    driver = marketer_setup
    time.sleep(5)
    logger.debug("Paused for 5 seconds")

    submissions = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='My Submissions']"))
    )
    submissions.click()
    logger.info("Clicked the 'My Submissions' link")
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
    time.sleep(10)
    #pagination
    logger.info(f"Clicking the second page in submissions list")
    second_page1 = driver.find_element(By.XPATH, "//button[normalize-space()='2']")
    driver.execute_script("arguments[0].click();", second_page1)
    logger.info(f"Successfully clicked the second page in submissions list")
    time.sleep(5)
    logger.info(f'Clicking the first page in submissions list')
    first_page = driver.find_element(By.XPATH, "//button[normalize-space()='1']")
    driver.execute_script("arguments[0].click();", first_page)
    logger.info(f"Successfully clicked the first page in submissions list")
    time.sleep(3)


    logger.info("Clicking the view button")
    view_button = WebDriverWait(driver, 20).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='View Submissions']"))
    )
    view_button.click()
    logger.info("Clicked the 'View Submissions' button")

    time.sleep(5)


def test_interviews(marketer_setup):
    driver = marketer_setup
    time.sleep(5)
    logger.info(f"Clicking the Interviews Link")
    interviews_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Interviews']"))
    )
    interviews_link.click()
    logger.info(f"Successfully Clicked the Interviews Link")
    time.sleep(15)
    logger.info(f"Clicking the View Interviews Button")
    view_interviews_button = driver.find_element(By.XPATH, "//button[normalize-space()='View Interviews']")
    driver.execute_script("arguments[0].click();", view_interviews_button)
    logger.info(f"Successfully Clicked the View Interviews Button")
    time.sleep(10)


def test_placements(marketer_setup):
    driver = marketer_setup
    time.sleep(5)
    logger.info(f"Clicking the Placements Link")
    placements_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Placements']"))
    )
    placements_link.click()
    logger.info(f"Successfully Clicked the Placements Link")
    time.sleep(10)

def test_job_market_AI(marketer_setup):
    job_title = "Python Developer"
    driver = marketer_setup
    time.sleep(5)
    logger.info(f"Clicking the Job Market AI")
    jobmarket_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//li[9]//a[1]"))
    )
    jobmarket_link.click()
    logger.info(f"Successfully Clicked the Job Market Link")
    time.sleep(10)
    logger.info(f"Entered Job Title:{job_title}")
    job_title_input = driver.find_element(By.XPATH, "//input[@id='job_title']")
    job_title_input.send_keys(job_title)
    logger.info(f"Clicking the Select a Date posted")
    date_posted = driver.find_element(By.XPATH, "//span[@aria-label='Select a date range']")
    actions = ActionChains(driver)
    actions.move_to_element(date_posted).click().perform()
    logger.info(f"Successfully Clicked the Select a Date Posted field")
    logger.info(f"Clicking the Last 30 days option from the list")
    last_30_days = driver.find_element(By.XPATH, "//span[normalize-space()='Last 30 Days']")
    actions = ActionChains(driver)
    actions.move_to_element(last_30_days).click().perform()
    logger.info(f"Clicked the Last 30 Days option from the List")
    logger.info(f"CLicking the state filter to select state")
    state = driver.find_element(By.XPATH, "//span[@id='state']")
    actions = ActionChains(driver)
    actions.move_to_element(state).click().perform()
    logger.info(f"Successfully Clicked the state filter to select state")
    logger.info(f"Clicking the Arizona state from the list")
    Arizona = driver.find_element(By.XPATH, "//span[normalize-space()='Arizona']")
    actions = ActionChains(driver)
    actions.move_to_element(Arizona).click().perform()
    logger.info(f"Successfully Clicked the Arizona as state from the list")
    logger.info(f"Clicking the Pply filters Button")
    apply_button = driver.find_element(By.XPATH, "//button[normalize-space()='Apply Filters']")
    driver.execute_script("arguments[0].click();", apply_button)
    logger.info(f"Successfully Clicked the Apply Filters Button")
    time.sleep(5)
    logger.info(f"Clicking the clear Button")
    clear_button = driver.find_element(By.XPATH, "//button[normalize-space()='Clear']")
    driver.execute_script("arguments[0].click();", clear_button)
    logger.info(f"Successfully Clicked the Clear Button")
    time.sleep(10)

def test_side_bar(marketer_setup):
    driver = marketer_setup
    time.sleep(5)
    logger.info(f"Clicking the side bar")
    side_bar_link = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[@id='close-sidebar']"))
    )
    side_bar_link.click()
    logger.info(f"Successfully Clicked the Side Bar")
    time.sleep(5)

def test_sidebar_color(marketer_setup):
    driver = marketer_setup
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

def test_dark_side_bar(marketer_setup):
    driver = marketer_setup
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

def test_notifications(marketer_setup):
    driver = marketer_setup
    time.sleep(5)
    logger.info(f"Clicking the Notifications Button")
    notifications_button = driver.find_element(By.XPATH, "//button[@data-dropdown-toggle='dropdown']")
    driver.execute_script("arguments[0].click();", notifications_button)
    logger.info(f"Successfully Clicked the Notifications Button")
    time.sleep(10)

def test_logout(marketer_setup):
    driver = marketer_setup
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