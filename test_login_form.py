from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DemoLoginTester:
    def __init__(self):
        # Initialize the Chrome driver
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)
        self.demo_url = "https://practicetestautomation.com/practice-test-login/"

    def test_successful_login(self):
        print("\n==== Launching the Application ====\n")
        try:
            print("Navigating to demo site...\n")
            self.driver.get(self.demo_url)

            # Locate elements using explicit waits
            username_field = self.wait.until(EC.presence_of_element_located((By.ID, "username")))
            password_field = self.driver.find_element(By.ID, "password")
            submit_button = self.driver.find_element(By.ID, "submit")

            # Fill the form
            print("Filling out login form...\n")
            username_field.send_keys("student")
            password_field.send_keys("Password123")
            
            # Submit
            submit_button.click()

            # Assert the success message
            print("Verifying success message...\n")
            success_locator = (By.CSS_SELECTOR, ".post-title")
            success_message = self.wait.until(EC.presence_of_element_located(success_locator))
            
            # The assertion
            assert "Logged In Successfully" in success_message.text, "Login assertion failed!"
            print(" \nPassed: Form filled and success message asserted successfully.")

        except Exception as e:
            print(f" \nFailed: {e}")
            
        finally:
            # Close the browser
            print("Closing browser...")
            self.driver.quit()

if __name__ == "__main__":
    # Run the test
    tester = DemoLoginTester()
    tester.test_successful_login()