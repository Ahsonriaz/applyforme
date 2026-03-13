from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time

def get_linkedin_url(company_name):
    query = f"{company_name} linkedin"

    # Setup Chrome options
    options = Options()
    # Comment out this line to run with browser UI
    # options.add_argument("--headless")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-blink-features=AutomationControlled")

    # Launch browser
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://www.google.com")

        # Accept cookies if popup appears
        try:
            consent_button = driver.find_element(By.XPATH, "//button/div[contains(text(),'Accept all')]")
            consent_button.click()
        except:
            pass  # No cookie prompt

        # Search for the company + LinkedIn
        search_box = driver.find_element(By.NAME, "q")
        search_box.send_keys(query)
        search_box.send_keys(Keys.RETURN)

        # Wait for results to load
        time.sleep(2)

        # Get first result
        results = driver.find_elements(By.CSS_SELECTOR, "div.yuRUbf > a")
        if results:
            return results[0].get_attribute("href")
        return "No results found."

    finally:
        driver.quit()


# Example usage
if __name__ == "__main__":
    company = "OpenAI"
    linkedin_url = get_linkedin_url(company)
    print("LinkedIn URL:", linkedin_url)
