from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time 
def test_login():
    # create driver object to control the browser
    driver=webdriver.Chrome()
    driver.maximize_window()
    # opens chrome browser
    driver.get("https://tutorialsninja.com/demo/index.php?route=common/home")
    # create a wait object - waits max 10 secs for obj to load
    wait= WebDriverWait(driver,10) 

    # click on the account dropdown
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[title='My Account']"))).click()

    #click on login option
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Login"))).click()

    # input the mail
    wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys("ljelifa@gmail.com")
    # input the password
    wait.until(EC.presence_of_element_located((By.ID, "input-password"))).send_keys("Lemon@98")
    # click login button
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR,"[value='Login']"))).click()

    # verify login successful
    assert "My Account" in driver.title
    print("Login Successful")

    # close the browser
    driver.quit()



