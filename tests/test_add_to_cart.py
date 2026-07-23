from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
from pages.add_to_cart_page import Add_To_Cart_Page
from pages.login_page import Login_Page
from pages.search_page import Search_Page
import config

def test_add_to_cart(driver):
    add_to_cart=Add_To_Cart_Page(driver)
    driver.get(config.URL)
    login_page=Login_Page(driver)
    login_page.navigate_to_login()
    login_page.enter_email(config.email)
    login_page.enter_password(config.password)
    login_page.click_login_button()
    search_page=Search_Page(driver)
    search_page.search_product(config.product)
    search_page.click_search_button()
    add_to_cart.click_product()
    add_to_cart.click_add_to_cart()
    wait=WebDriverWait(driver,10)
    success_msg=wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div.alert-success")))
    assert "You have added" in success_msg.text
    