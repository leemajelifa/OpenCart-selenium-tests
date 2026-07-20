from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_check_out():
    try:  
        # create a driver object to control browser 
        driver=webdriver.Chrome()
        driver.maximize_window()
        # open chrome browser
        driver.get("https://tutorialsninja.com/demo/index.php?route=common/home")
        # create wait object - wait max 10 secs for obj to load
        wait=WebDriverWait(driver,10)
        # click on the account drop down 
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[title=My Account]"))).click()
        # click on the login button
        wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Login"))).click()
        # input email
        wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys("ljelifa@gmail.com")
        # input password
        wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys("Lemon@98")
        # click on login
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[class='btn btn-primary']"))).click()

    finally: 
        driver.quit()

