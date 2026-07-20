from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_add_to_cart():
    try:
        # create driver object to control browser
        driver = webdriver.Chrome()
        driver.maximize_window()
        # open chrome browser
        driver.get("https://tutorialsninja.com/demo/index.php?route=common/home")
        # create wait object - wait max 10 sec for obj to load
        wait=WebDriverWait(driver,10)
        # click on the account dropdown
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[title='My Account']"))).click()
        # click on login option 
        wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Login"))).click()
        # input the mail
        wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys("ljelifa@gmail.com")
        # input the password
        wait.until(EC.presence_of_element_located((By.ID, "input-password"))).send_keys("Lemon@98")
        # click on login button
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[value='Login']"))).click()
        # verify login successful
        assert "My Account" in driver.title
        print("Login Successful")

        # search for the product
        # wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "[placeholder='Search']"))).send_keys("Monitor")
        wait.until(EC.presence_of_element_located((By.NAME, "search"))).send_keys("MacBook")

        # click the search button
        wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.btn-default.btn-lg'))).click()

        # Verify if product was found
        assert "MacBook" in driver.title
        print("It's found")

        # add the product to the cart
        wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='Add to Cart']"))).click()
        success= wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[class='alert alert-success alert-dismissible']")))
        # verify product added to cart
        assert "You have added MacBook to your shopping cart!" in success.text
        print("Item is successfully added to cart ")
    finally:
        driver.quit()