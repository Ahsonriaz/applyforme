from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument('--headless')  # Run Chrome in headless mode
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

# Update this path if your chrome binary is in a custom location
options.binary_location = "/home/ec2-user/chrome-linux64/chrome"

driver = webdriver.Chrome(executable_path="/usr/bin/chromedriver", options=options)

driver.get("https://www.google.com")
print("Page Title:", driver.title)

driver.quit()