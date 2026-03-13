from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import traceback
import tempfile



def get_jobs(driver):
    # Wait until job cards are loaded
    # Grab all job cards
# Extract job cards
    time.sleep(5)
    job_cards = driver.find_elements(By.CLASS_NAME, "card-title-link")

    results = []
    for card in job_cards:

        title = card.text
        print(title)
        job_link = card.get_attribute("href")
        
        # Get parent card element
        card_element = card.find_element(By.XPATH, "./ancestor::div[contains(@class, 'card')]")
        
        # Extract other details
        location = card_element.find_element(By.CLASS_NAME, "job-location").text
        company = card_element.find_element(By.CLASS_NAME, "card-company-name").text
        job_id = job_link.split("/")[-1]  # Assuming job ID is at the end of URL
        
        results.append({
            "title": title,
            "location": location,
            "company": company,
            "job_id": job_id,
        })

    print(results)
    driver.quit()


options = Options()
options.add_argument("--disable-gpu")
# options.add_argument("--headless")
options.add_argument("--window-size=1920,1080")  # Set window size!
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument('--disable-redirects')

print("RUNNING DICE SCRIPT...")


# Create the WebDriver with the headless option
driver = webdriver.Chrome(options=options)
driver.get("https://www.dice.com")
print(driver.current_url)


# Search for "data"
search_input = driver.find_element(By.ID, "typeaheadInput")
search_input.send_keys("data")
search_input.send_keys(Keys.RETURN)
time.sleep(5)  # Wait for results to load
##############################################################################################
all_filters_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//button[.//span[contains(text(), "All filters")]]'))
)
all_filters_button.click()

time.sleep(2)

# Find and click the "Today" filter option using the label text
today_filter = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//label[contains(text(), "Today")]'))
)
today_filter.click()

wait = WebDriverWait(driver, 3)

# Wait for the page to reload after clicking "Today"
WebDriverWait(driver, 10).until(
    EC.staleness_of(today_filter)  # Wait for the "Today" button to be stale
)

# Wait for the "Hybrid" checkbox to be clickable (after the page has updated)
hybrid_checkbox = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, '//label[.//text()[contains(., "Hybrid")]]//input[@type="checkbox"]'))
)

# Click the "Hybrid" checkbox
hybrid_checkbox.click()

##############################################################################
# Scroll to load more results (optional)
# driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(3)



# Get the container for all job cards
results_container = driver.find_element(By.CSS_SELECTOR, 'div[data-testid="jobSearchResultsContainer"]')

# Locate individual job card divs (based on your HTML structure)
job_cards = results_container.find_elements(
    By.XPATH,
    './/div[contains(@class, "flex") and @data-id and @data-job-guid]'
)

print(job_cards)

results = []

for card in job_cards:
    try:
        job_id = card.get_attribute("data-id")

        title_elem = card.find_element(By.CSS_SELECTOR, 'a[data-testid="job-search-job-detail-link"]')
        title = title_elem.text

        print(title)

        # Company name from the <p> tag
        company_elem = card.find_element(
            By.XPATH,
            './/p[contains(@class, "line-clamp") and contains(@class, "text-sm")]'
        )
        company = company_elem.text

        print(company)

        location_elem = card.find_element(
            By.XPATH,
            './/p[contains(@class, "text-sm") and contains(@class, "text-zinc-600")]'
        )
        location = location_elem.text

        print(location)

        # # Extract title
        # title_elem = card.find_element(By.CLASS_NAME, "card-title-link")
        # title = title_elem.text
        # job_link = title_elem.get_attribute("href")

        # # Extract company and location
        # company = card.find_element(By.CLASS_NAME, "card-company-name").text
        # location = card.find_element(By.CLASS_NAME, "job-location").text

        # results.append({
        #     "title": title,
        #     "company": company,
        #     "location": location,
        #     "job_id": job_id,
        #     "job_guid": job_guid,
        #     "job_link": job_link
        # })
    except Exception as e:
        print(f"Error processing job card: {e}")

driver.quit()

# # Output the results
# for job in results:
#     print(job)

