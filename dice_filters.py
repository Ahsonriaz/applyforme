from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Set Chrome options for headless mode
options = Options()
options.add_argument("--headless")  # Run in headless mode
options.add_argument("--disable-gpu")  # Disable GPU hardware acceleration
options.add_argument("--window-size=1920x1080")  # Set window size (optional)

# Create the WebDriver with the headless option
driver = webdriver.Chrome(options=options)
driver.get("https://www.dice.com/")

# Perform job search (just like before)
search_input = driver.find_element(By.ID, "typeaheadInput")
search_input.clear()
search_input.send_keys("Data Engineer")
search_input.send_keys(Keys.RETURN)

WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.CLASS_NAME, "card-header"))
)

search = driver.find_elements(By.CLASS_NAME, "card-header")
h = search[1].find_elements(By.TAG_NAME, 'a')
for i in h:
    print('1')
    print(i.get_attribute('id'))
driver.quit()
