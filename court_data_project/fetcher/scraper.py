from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

def fetch_case_details(case_type, case_number, filing_year):
    options = webdriver.ChromeOptions()
    options.add_argument('--headless=new')  # Remove this line if you want to see the browser
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://delhihighcourt.nic.in/case.asp")
        time.sleep(2)  # Let the page load

        # Click on "Case Number" tab
        driver.find_element(By.XPATH, "//a[text()='Case Number']").click()
        time.sleep(1)

        # Select Case Type
        case_type_dropdown = Select(driver.find_element(By.ID, "ddlCaseType"))
        case_type_dropdown.select_by_visible_text(case_type)

        # Fill Case Number and Year
        driver.find_element(By.ID, "txtCaseNo").send_keys(case_number)
        driver.find_element(By.ID, "txtCaseYear").send_keys(filing_year)

        # Tell user to enter CAPTCHA manually
        input("⚠ Please solve CAPTCHA in browser and press Enter here to continue...")

        # Click submit
        driver.find_element(By.ID, "btnSearch").click()
        time.sleep(5)  # Wait for results to load

        # Extract case details (example)
        parties = driver.find_element(By.ID, "lblPetitioner").text + " vs " + driver.find_element(By.ID, "lblRespondent").text
        filing_date = driver.find_element(By.ID, "lblFilingDate").text
        next_hearing = driver.find_element(By.ID, "lblNextDate").text
        pdf_link = driver.find_element(By.PARTIAL_LINK_TEXT, ".PDF").get_attribute("href")

        return {
            "parties": parties,
            "filing": filing_date,
            "hearing": next_hearing,
            "pdf": pdf_link
        }

    except Exception as e:
        return {"error": str(e)}

    finally:
        driver.quit()