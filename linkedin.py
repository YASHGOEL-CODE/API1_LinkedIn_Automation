import re
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import LINKEDIN_EMAIL, LINKEDIN_PASSWORD

import time


def get_visible_element(elements):
    """
    Returns the first visible and enabled element.
    """
    for element in elements:
        if element.is_displayed() and element.is_enabled():
            return element
    return None


def open_linkedin():

    print("Opening Chrome...")

    options = Options()

    # Keep Chrome open even if the program crashes
    options.add_experimental_option("detach", True)

    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(
        service=service,
        options=options
    )

    driver.maximize_window()

    wait = WebDriverWait(driver, 20)

    print("Opening LinkedIn Login Page...")

    driver.get("https://www.linkedin.com/login")

    # Wait until email box appears
    wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "input[type='email']")
        )
    )

    # ---------------- EMAIL ----------------

    print("Finding visible email box...")

    email_boxes = driver.find_elements(By.CSS_SELECTOR, "input[type='email']")
    email_box = get_visible_element(email_boxes)

    if email_box is None:
        raise Exception("Visible Email Box not found.")

    print("Entering Email...")

    email_box.clear()
    email_box.send_keys(LINKEDIN_EMAIL)

    # ---------------- PASSWORD ----------------

    print("Finding visible password box...")

    password_boxes = driver.find_elements(By.CSS_SELECTOR, "input[type='password']")
    password_box = get_visible_element(password_boxes)

    if password_box is None:
        raise Exception("Visible Password Box not found.")

    print("Entering Password...")

    password_box.clear()
    password_box.send_keys(LINKEDIN_PASSWORD)

    # ---------------- SIGN IN ----------------

    print("Finding Sign In button...")

    buttons = driver.find_elements(By.TAG_NAME, "button")

    sign_in_button = None

    for button in buttons:

        if (
            button.is_displayed()
            and button.is_enabled()
            and button.text.strip() == "Sign in"
        ):
            sign_in_button = button
            break

    if sign_in_button is None:
        raise Exception("Sign In button not found.")

    print("Clicking Sign In...")

    driver.execute_script(
        "arguments[0].scrollIntoView(true);",
        sign_in_button
    )

    time.sleep(1)

    driver.execute_script(
        "arguments[0].click();",
        sign_in_button
    )

    print("\nWaiting for you to complete LinkedIn verification...")

    wait.until(
        EC.url_contains("/feed")
    )

    print("\n===================================")
    print("LOGIN SUCCESSFUL")
    print("===================================")

    print("Current URL:")
    print(driver.current_url)



    
    

    print("\nFinding Search Box...")

    # Give LinkedIn time to finish rendering the header
    time.sleep(5)

    search_box = driver.find_element(
        By.CSS_SELECTOR,
        "input[placeholder='Search']"
    )

    print("Search Box Found!")

    # Click using JavaScript (avoids stale click issues)
    driver.execute_script("arguments[0].click();", search_box)

    time.sleep(1)

    # Find it again after clicking
    search_box = driver.find_element(
        By.CSS_SELECTOR,
        "input[placeholder='Search']"
    )

    search_box.send_keys(Keys.CONTROL + "a")
    search_box.send_keys(Keys.DELETE)

    search_keyword = "Java Developer Contract"

    print(f"Searching for: {search_keyword}")

    for ch in search_keyword:
        search_box.send_keys(ch)
        time.sleep(0.08)

    time.sleep(1)

    search_box.send_keys(Keys.ENTER)

    print("Search Submitted!")
    # ------------------------------------------
    # CLICK POSTS TAB
    # ------------------------------------------

    print("\nWaiting for Search Results...")

    wait.until(
        EC.url_contains("/search/results")
    )

    print("Search Results Loaded!")

    time.sleep(3)

    print("Opening Posts Search Page...")

    driver.get(
        "https://www.linkedin.com/search/results/content/?keywords=Java%20Developer%20Contract&origin=GLOBAL_SEARCH_HEADER"
    )

    time.sleep(5)

    driver.get(
        "https://www.linkedin.com/search/results/content/?keywords=Java%20Developer%20Contract&origin=GLOBAL_SEARCH_HEADER"
    )

    wait.until(
        EC.url_contains("/search/results/content")
    )

    time.sleep(3)

    print("Posts Page Loaded!")

    print("\nCurrent URL:")
    print(driver.current_url)

    print("\nWaiting for posts to load...")
    time.sleep(5)

    print("\nCurrent URL:")
    print(driver.current_url)

    print("\nLooking for all DIVs containing 'Hiring' or 'Java'...")

    print("\nLooking for Feed Posts...")

    posts = driver.find_elements(
        By.XPATH,
        "//*[contains(text(),'Feed post')]"
    )

    print(f"\nTotal Posts Found: {len(posts)}")

    for i, post in enumerate(posts):

        print("\n==========================")
        print("POST", i + 1)

        try:
            container = post.find_element(By.XPATH, "..")   # LEVEL 1
            container = container.find_element(By.XPATH, "..")   # LEVEL 2

            links = container.find_elements(By.TAG_NAME, "a")

            print("Total links:", len(links))

            for link in links:
                href = link.get_attribute("href")

                if href and "/in/" in href:
                    print("\nPROFILE FOUND")
                    name = link.text.split("•")[0].strip()

                    print("Recruiter :", name)
                    print("Profile   :", href)
                    print("URL  :", href)

        except Exception as e:
            print(e)

    input("\nPress ENTER for next post...")
    input("\nPress ENTER to close browser...")

    driver.quit()
    
    # input("\nPress ENTER to close browser...")

    # driver.quit()

    # print("Browser Closed.")