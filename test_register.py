from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_register():

# Launch the chrome browser
    driver=webdriver.Chrome()
    driver.maximize_window()
    # Open browser and navigate to home page
    driver.get("https://tutorialsninja.com/demo/index.php?route=common/home")
    # Waits until the page loads max for 10 secs
    wait= WebDriverWait(driver, 10)
    # click on account dropdown
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[title='My Account']"))).click()
    # driver.find_element(By.XPATH, "//a[@title='My Account'exit]").click()
    
    # click on the register option
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Register"))).click()
    # input the first name
    wait.until(EC.presence_of_element_located((By.ID, "input-firstname"))).send_keys("Leema")
    # input lastname
    wait.until(EC.presence_of_element_located((By.NAME, "lastname"))).send_keys("Serrao")
    # input the email
    wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys("suzan@gmail.com")
    # input number
    wait.until(EC.presence_of_element_located((By.NAME, "telephone"))).send_keys(9902698158)
    # input password
    wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys("Lemon@98")
    # confirm password
    wait.until(EC.presence_of_element_located((By.NAME, "confirm"))).send_keys("Lemon@98")
    # click on no for newsletter
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='0']"))).click()
    # click on agree policy check box
    wait.until(EC.element_to_be_clickable((By.NAME, "agree"))).click()
    # click on register button
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Continue']"))).click()
    
    #verify if registration was succcessful
        # Finds div success element and stores in sucess_message variable
    success_message=wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div#common-success")))
    # checks if  success msg contains this text 
    assert "Your Account Has Been Created" in success_message.text
    # print on the terminal
    print("Registration Successful")

    # close the driver
    driver.quit()

