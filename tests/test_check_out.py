# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
import pytest
import config
from pages.login_page import Login_Page
from pages.search_page import Search_Page
from pages.add_to_cart_page import Add_To_Cart_Page
from pages.check_out_page import Check_Out_Page
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def test_check_out(driver):
    check_out=Check_Out_Page(driver)
    driver.get(config.URL)
    login=Login_Page(driver)
    login.navigate_to_login()
    login.enter_email(config.email)
    login.enter_password(config.password)
    login.click_login_button()
    search=Search_Page(driver)
    search.search_product(config.product)
    search.click_search_button()
    add_to_cart=Add_To_Cart_Page(driver)
    add_to_cart.click_product()
    add_to_cart.click_add_to_cart()
    check_out.click_shopping_cart()
    check_out.click_check_out()
    check_out.click_new_address()
    check_out.enter_firstname(config.firstName)
    check_out.enter_lastname(config.lastName)
    check_out.enter_address(config.address)
    check_out.enter_city(config.city)
    check_out.enter_postcode(config.postcode)
    check_out.enter_country(config.country)
    check_out.enter_region(config.region)
    check_out.continue_billing_details()    
    check_out.continue_delivery_details()
    check_out.continue_delivery_method()
    check_out.click_terms_conditions()
    check_out.continue_payment_method()
    check_out.confirm_order()
    wait=WebDriverWait(driver,10)
    success_message=wait.until(EC.presence_of_element_located((By.ID, "common-success")))
    assert "order has been placed" in success_message.text
    check_out.success_continue()







    # try:  
    #     # create a driver object to control browser 
    #     driver=webdriver.Chrome()
    #     driver.maximize_window()
    #     # open chrome browser
    #     driver.get("https://tutorialsninja.com/demo/index.php?route=common/home")
    #     # create wait object - wait max 10 secs for obj to load
    #     wait=WebDriverWait(driver,10)
    #     # click on the account drop down 
    #     wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[title=My Account]"))).click()
    #     # click on the login button
    #     wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Login"))).click()
    #     # input email
    #     wait.until(EC.presence_of_element_located((By.NAME, "email"))).send_keys("ljelifa@gmail.com")
    #     # input password
    #     wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys("Lemon@98")
    #     # click on login
    #     wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[class='btn btn-primary']"))).click()

    # finally: 
    #     driver.quit()

