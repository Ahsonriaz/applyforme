from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import traceback
import tempfile


def click_filters(driver, date_posted, employment_type, employer_type,
                  work_setting):
    try:
        wait = WebDriverWait(driver, 3)

        # # Click date filter
        if date_posted != 'None':
            
            time.sleep(5)
            # Escaped CSS selector — remember colons need to be escaped with backslashes in CSS
            selector = '#react-aria-\\:R54t9jsulafcq\\: > div > label:nth-child(4)'

            element = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, selector)))

            # Scroll into view if needed
            driver.execute_script("arguments[0].scrollIntoView(true);", element)

            # Click
            element.click()
            print(f"Clicked date filter: {date_posted}")

            # Wait for job cards to refresh
            wait.until(EC.staleness_of(driver.find_element(By.CLASS_NAME, "card-header")))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "card-header")))
        
        ###################################################################################
        # # Click employment type filter
        if employment_type != 'None':    
            xpath = f"//span[@data-cy='facet-group-toggle' and contains(., '{employment_type}')]"
            facet = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            facet.click()
            print(f"Clicked facet toggle: {employment_type}")

            wait.until(EC.staleness_of(driver.find_element(By.CLASS_NAME, "card-header")))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "card-header")))


        ###################################################################################
        # # Click employer type filter
        if employer_type != 'None':
            xpath = f"//span[@data-cy='facet-group-toggle' and contains(., '{employer_type}')]"
            facet = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            facet.click()
            print(f"Clicked facet toggle: {employer_type}")

            # wait.until(EC.staleness_of(driver.find_element(By.CLASS_NAME, "card-header")))
            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "card-header")))

        ###################################################################################
        # # Click work_setting filter
        if work_setting != 'None':
            xpath = f"//span[@data-cy='facet-group-toggle' and contains(., '{work_setting}')]"
            facet = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            facet.click()
            print(f"Clicked facet toggle: {work_setting}")

            wait.until(EC.presence_of_element_located((By.CLASS_NAME, "card-header")))

        ###########################################################################################

        return True


    except Exception as e:
        print(f"Error during filter clicks: {e}")
        traceback.print_exc()
        return False
    
def click_filters_alternative(driver, date_posted, employment_type, employer_type,
                  work_setting):
    if date_posted == 'None' and employer_type == 'None' and employment_type == 'None' and work_setting == 'None':
        return True
    try:
        
        
        all_filters_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button[.//span[contains(text(), "All filters")]]'))
        )
        all_filters_button.click()

        time.sleep(2)

        if date_posted != 'None':
            # Find and click the "Today" filter option using the label text
            today_filter = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, '//label[contains(text(), "{date_posted}")]'))
            )
            today_filter.click()

        return True


    except Exception as e:
        print(f"Error during filter clicks: {e}")
        traceback.print_exc()
        return False

def get_jobs(driver):
    # Wait until job cards are loaded
    # Grab all job cards
    wait = WebDriverWait(driver, 3)
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "card-header")))

    job_cards = driver.find_elements(By.CLASS_NAME, "card-header")

    my_dict = {
    "title": [],
    "company": [],
    "location": [],
    "job_id": [],
    }

    # Loop through job cards and print details
    for card in job_cards:
        try:
            # Extract job title
            title = card.find_element(By.CSS_SELECTOR, "a.card-title-link").text
            
            # Extract company name
            company = card.find_element(By.CSS_SELECTOR, "div.card-company a").text
            
            # Extract location
            location = card.find_element(By.CSS_SELECTOR, "span.search-result-location").text

            #Extract date posted
            
            # Extract job URL (href attribute)
            job_id = card.find_elements(By.TAG_NAME, "a")[0].get_attribute('id')

            my_dict["title"].append(title)
            my_dict["location"].append(location)
            my_dict["job_id"].append(job_id)
            my_dict["company"].append(company)
        
        except Exception as e:
            print(f'Error: {e} - Skipping a job card')

    return my_dict

def get_jobs_alternate(driver):
    # Wait until job cards are loaded
    # Grab all job cards
    print('Getting Jobs from ', driver.current_url)
    wait = WebDriverWait(driver, 3)

    time.sleep(10)

    job_cards = wait.until(EC.presence_of_all_elements_located((
    
    By.XPATH, '//div[@data-id and @data-job-guid]'
    )))
    
    print('NUMBER OF JOBS FROM PAGE FETCHED ARE: ', len(job_cards))
    
    my_dict = {
    "title": [],
    "company": [],
    "location": [],
    "job_id": [],
    }

    # Loop through job cards and print details
    for card in job_cards:
        try:
            # Extract job title
            title = card.find_element(By.CSS_SELECTOR, 'a[data-testid="job-search-job-detail-link"]').text
            
            # Extract company name
            company = card.find_element(
            By.XPATH,
            './/p[contains(@class, "line-clamp") and contains(@class, "text-sm")]'
            ).text

            # Extract location
            location = card.find_element(
            By.XPATH,
            './/p[contains(@class, "text-sm") and contains(@class, "text-zinc-600")]'
            ).text


            #Extract date posted
            
            # Extract job URL (href attribute)
            job_id = card.get_attribute("data-id")

            my_dict["title"].append(title)
            my_dict["location"].append(location)
            my_dict["job_id"].append(job_id)
            my_dict["company"].append(company)
        
        except Exception as e:
            print(f'Error: {e} - Skipping a job card')

    return my_dict

def run_dice(job_title, page, location= "USA", date_posted = "SEVEN", employment_type = "None", 
             employer_type = "None", work_setting = "None", easy_apply = "False"):
    
    options = Options()
    options.add_argument("--disable-gpu")
    options.add_argument("--headless")
    options.add_argument("--window-size=1920,1080")  # Set window size!
    

    jobs = None
    print("RUNNING DICE SCRIPT...")
    try: 
        # Create the WebDriver with the headless option
        driver = webdriver.Chrome(options=options)
        if easy_apply == "True":
            URL = f"https://www.dice.com/jobs?filters.easyApply=true&filters.postedDate={date_posted}&location={location}&q={job_title}&page={page}"

        
        else:
            URL = f"https://www.dice.com/jobs?filters.postedDate={date_posted}&location={location}&q={job_title}&page={page}"
        driver.get(URL)


        driver.set_window_size(1920, 1080)  # Set a large desktop resolution
        time.sleep(2)
        driver.execute_script("window.scrollTo(0, 500)")

    # # Perform job search (just like before)
    #     search_input = driver.find_element(By.ID, "typeaheadInput")
    #     search_input.clear()
    #     search_input.send_keys(job_title)
    #     location_input = driver.find_element(By.ID, "google-location-search")
    #     location_input.clear()
    #     location_input.send_keys(location)
    #     search_input.send_keys(Keys.RETURN)

    #     # Remove the scheme (https://) and check what's immediately after dice.com
    #     after_domain = driver.current_url.split("dice.com")[-1]

        try:

            print('NEW  REACT DYNAMIC PAGE USED, RUNNING SCRIPT FOR PLATFORM VERSION')

            '''
            options for click_filters function
            ** FOR NO FILTER DO NOT DEFINE PARAMETER **
            ** DEFAULT IS NO FILTERS ** 
            date_posted: Any Date, Today, Last 3 Days, Last 7 Days
            employment_type: Full-time, Part-time, Contract, Third Party
            employer_type: Direct Hire, Recruiter, Other
            work_settings: On-Site, Remote, Hybrid 
            '''
                        
            # click_filters_alternative(driver, date_posted=date_posted, employment_type=employment_type, 
                                            # employer_type = employer_type, work_setting=work_setting)
            time.sleep(5)
            
            jobs = get_jobs_alternate(driver)
        
        except:
            try:

                print('OLD VERSION LOADED, NON PLATFORM SCRIPT RUNNING')

                '''
                options for click_filters function
                ** FOR NO FILTER DO NOT DEFINE PARAMETER **
                ** DEFAULT IS NO FILTERS ** 
                date_posted: Any Date, Today, Last 3 Days, Last 7 Days
                employment_type: Full-time, Part-time, Contract, Third Party
                employer_type: Direct Hire, Recruiter, Other
                work_settings: On-Site, Remote, Hybrid 
                '''
                            
                click_filters(driver, date_posted=date_posted, employment_type=employment_type, 
                                                employer_type = employer_type, work_setting=work_setting)
                # time.sleep(10)
                
                jobs = get_jobs(driver)
            except:
                print('PAGE LAYOUT UNKNOWN')
    finally:
        driver.quit()
        return jobs
    
# print(run_dice("Data Scientist", 1, location= "USA", date_posted = "SEVEN", employment_type = "None", 
#              employer_type = "None", work_setting = "None", easy_apply = "True"))