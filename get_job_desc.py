from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def get_descs(job_id):

    # Set Chrome options for headless mode
    options = Options()
    options.add_argument("--headless")  # Run in headless mode
    options.add_argument("--disable-gpu")  # Disable GPU hardware acceleration
    options.add_argument("--window-size=1920x1080")  # Set window size (optional)

    job_description = "None" 
    job_details = "None" 
    time_ago_text = "None"
    tries = 0
    
    print('RUNNING DESCRIPTION DICE...')
    try:
        run_correctly = False
        
        while run_correctly == False and tries < 3:
            print("RUNNING DESC FUNC")
            
            try: 
                # Create the WebDriver with the headless option
                driver = webdriver.Chrome(options=options)
                driver.get(f"https://www.dice.com/job-detail/{job_id}")

                WebDriverWait(driver, 30).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "job-description"))
                )

                description = driver.find_elements(By.CLASS_NAME, "job-description")

                print('FOUND DESCRIPTION')

                try: 
                    button = driver.find_elements(By.ID, 'descriptionToggle')
                    driver.execute_script("arguments[0].click();", button[0])
                    print('View More Button Clicked')
                except:
                    print('no button to click')

                try:

                    job_description = description[0].find_element(By.ID, 'jobDescription').text.replace('\n',' ')

                    print('Description found')
                
                except: 
                    print('description could not be fetched')
                
                try: 
                    job_details = driver.find_elements(By.CLASS_NAME, 'job-overview_jobDetails__kBakg')[0].text.replace('\n',' | ')
                    print('Job Details Fetched')
                except:
                    print('job details could not be retrived')
                
                try:
                    time_ago_text = driver.find_element(By.ID, "timeAgo").text
                
                except Exception as e:
                    time_ago_text = 'N/A'
                    print(f'coult not find time posted {e}')

                run_correctly = True
            
            except Exception as e:
                run_correctly = False
                tries += 1
                print(f'Something went wrong with job desc function error, trying again: {e}')
    finally:
        driver.quit()
        return job_description, job_details, time_ago_text