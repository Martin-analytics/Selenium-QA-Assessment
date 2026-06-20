#  Automated QA Login Assessment

## Overview
This repository contains an automated End-to-End test script built to validate the user login journey on a standard practice environment. It was developed to demonstrate fundamental browser automation, stable element location, and clear test structuring.

## Technologies Used
* **Language:** Python 3.x
* **Automation Framework:** Selenium WebDriver
* **Browser:** Google Chrome

## Concepts Demonstrated
* **Class-Based Structure:** The test is encapsulated within a Python Class (`DemoLoginTester`), establishing a foundational architecture that can easily be scaled into a full Page Object Model (POM).
* **Stable Locators:** Utilizes reliable ID and CSS Selectors to prevent flaky tests.
* **Explicit Waits:** Replaces unreliable `time.sleep()` calls with `WebDriverWait` and `ExpectedConditions` to ensure the script only executes when the DOM is fully ready.
* **Assertions:** Validates successful navigation and form submission by asserting the presence of specific success text on the resulting page.

## Setup & Installation

**1. Clone the repository:**
git clone https://github.com/Martin-analytics/Selenium-QA-Assessment

**2. Navigate to the directory:**
cd Selenium-QA-Assessment

**3. Install required dependencies:**
pip install selenium

*Note: Ensure you have the latest version of Google Chrome installed. Selenium Manager will automatically handle the ChromeDriver setup.*

## How to Run the Test
Execute the following command in your terminal:

python test_login_form.py

## Author
**Martin Diarua** 

**Python Developer & QA Tester**