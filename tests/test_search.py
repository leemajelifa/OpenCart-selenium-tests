import pytest
from pages.search_page import Search_Page
from pages.login_page import Login_Page
from selenium import webdriver
import config
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

def test_search(driver):
    search_page =Search_Page(driver)
    driver.get(config.URL)
    login_page=Login_Page(driver)
    login_page.navigate_to_login()
    login_page.enter_email(config.email)
    login_page.enter_password(config.password)
    login_page.click_login_button()
    search_page.search_product(config.product)
    search_page.click_search_button()
    wait=WebDriverWait(driver,10)
    # product_link= wait.until(EC.presence_of_element_located((By.LINK_TEXT, "iPhone")))
    # assert config.product in product_link
    results= driver.find_elements(By.CSS_SELECTOR, "div.product-layout")
    assert len(results)>0
    
    
