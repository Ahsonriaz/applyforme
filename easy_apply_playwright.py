from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

def easily_apply(EMAIL: str, PASSWORD: str, job_ids: list):

    job_status_dict = {}

    def add_record(job_id, status, reason=""):
        if job_id not in job_status_dict:
            job_status_dict[job_id] = []
        job_status_dict[job_id].append({
            "status": status,
            "reason": reason
        })

    # --- Set up the Chrome driver ---
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--headless")
    driver = webdriver.Chrome(service=Service(), options=options)

    try:
        # --- Step 1: Open Dice login page ---
        driver.get("https://www.dice.com/dashboard/login")
        print("Opened Dice login page.")

        # --- Step 2: Enter email ---
        email_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email'][name='email']"))
        )
        email_input.send_keys(EMAIL)
        print("Entered email.")

        # --- Step 3: Click "Continue" ---
        continue_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='sign-in-button']"))
        )
        
        # Handle overlay if needed
        try:
            overlay = driver.find_element(By.ID, "cmpwrapper")
            driver.execute_script("arguments[0].remove();", overlay)
            print("Overlay removed.")
        except:
            pass  # No overlay present

        # Scroll and click continue
        driver.execute_script("arguments[0].scrollIntoView(true);", continue_button)
        continue_button.click()
        print("Clicked Continue.")

        # --- Step 4: Wait for password field to appear ---
        password_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='password'][name='password']"))
        )
        time.sleep(1)  # Small buffer to ensure UI stability
        password_input.send_keys(PASSWORD)
        print("Entered password.")

        # --- Step 5: Click final "Sign In" ---
        sign_in_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-testid='submit-password']"))
        )
        driver.execute_script("arguments[0].scrollIntoView(true);", sign_in_button)
        sign_in_button.click()
        print("Clicked final Sign In.")

        time.sleep(5)

        counter = 0

        for i in job_ids:

            counter = counter+1
            print("Job Application Number: ", counter)

            job_url = f"https://www.dice.com/job-detail/{i}"

                # Step 7: Navigate to job page
            try:
                driver.get(job_url)
                print(f"Navigated to job page: {job_url}")
            
            except:
                print("JOB ID INVALID")
                add_record(i, "Failed", "Job ID is invalid.")
                continue    

            wait = WebDriverWait(driver, 2)

            time.sleep(3)

            try:
                # Wait for the custom element to be present in DOM
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "apply-button-wc")))

                # Get the host of the shadow DOM
                shadow_host = driver.find_element(By.CSS_SELECTOR, "apply-button-wc")

                # Access its shadow root
                shadow_root = driver.execute_script("return arguments[0].shadowRoot", shadow_host)

                # Find and click the button directly inside the shadow DOM
                easy_apply_btn = shadow_root.find_element(By.CSS_SELECTOR, "div button")

                easy_apply_btn.click()

                time.sleep(3)

                num_tabs = len(driver.window_handles)
                new_tabs = driver.window_handles
                print(num_tabs)
                if num_tabs > 1:
                    driver.switch_to.window(new_tabs[-1])
                    driver.close()
                    driver.switch_to.window(new_tabs[0])
                    print("Easy Apply Not Available")
                    add_record(i, "Failed", "Easy Apply function is not available.")
                    continue
                else: 
                    print("✅ Clicked Easy Apply button")

            except Exception as e:
                print(f"❌ Easy Apply button not found or not clickable (Shadow DOM): {e}")
                add_record(i, "Failed", "Application button not found/ already applied.")
                continue

            time.sleep(3)

            try: 
                next_button = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-next.seds-button-primary"))
                )
                driver.execute_script("arguments[0].scrollIntoView(true);", next_button)
                next_button.click()
                print("✅ Clicked Next button")
            except:
                add_record(i, "Failed", "Easy Apply format invalid.")
                print("Next not clicked")
                continue

            time.sleep(3)

            try:
                # Wait and click the "Submit" button (with text "Submit")
                submit_button = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-next.seds-button-primary"))
                )
                # Confirm button text is "Submit"
                if submit_button.text.strip().lower() == "submit":
                    driver.execute_script("arguments[0].scrollIntoView(true);", submit_button)
                    submit_button.click()
                    print("✅ Clicked Submit button")
            except:
                add_record(i, "Failed", "Easy Apply format invalid.")
                print("could not click submit")
                continue

            time.sleep(3)
            add_record(i, "Success", "Application submitted.")
            print("JOB SUBMITTED")

    except Exception as e:
        print(f"Error during login process: {e}")

    finally:
        # Optional: Keep the browser open or close after delay
        time.sleep(5)
        driver.quit()
        jobs_returned = sum(len(v) for v in job_status_dict.values())
        if jobs_returned == 0:
            return "Failed, Invalid Login Credentials"
        else:
            return job_status_dict
    

# # Replace these with your credentials
# EMAIL = "ahson@caisol.com"
# PASSWORD = "Caisol786"
# job_ids = [
#     '23bd77fbd8dcbe412719869f4b738e58',
#     '2fb48bbce6649e1f46fe3d6facc6f5b8',
#     'ff7e1166c258f1e7cd185ab9043afbdb',
#     '19be9025c21af3b2b36ded99cc800aec',
#     '6c0eb6b788cf62fc1734f2784cd7f50b',
#     '8e1eacf0e7a689648cbe8937f252a749',
#     '2969a26652a21396723d36f7fb45d448',
#     '4f93e55d8b7cd871c7ff11152fbf415f',
#     'c7cb2223a7dc2848c42a0282bbf1972b',
#     '62037c10ea017e235893aa2ef1d88179',
#     '62bc89ebe069bfa0c904864cbc7baf7f',
#     '914a0d8183d179d4b46553e6639201d5',
#     '7da81e8e5ef7f006ee035451876d7091',
#     'a1bd6f57cfcab0406d4fc884381cc9eb',
#     '709f190103c4c9ab97519ab3d845a74c',
#     'a69438b2f687409466169c23100fa93f',
#     'f81f5e10d90f62e863ca1529d7977f06',
#     'b11048116079bd859a3dd89ff7dad374',
#     '2d6a377c18d324f3b021063cbd710b44',
#     'cb84ad268641bf4db571546246812542'
# ]


# print(easily_apply(EMAIL, PASSWORD, job_ids))