import pytest
from pages.register_page import Register_Page
from selenium import webdriver
import config
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait



def test_register(driver):
    register_page= Register_Page(driver)
    driver.get(config.URL)
    register_page.navigate_to_register()
    register_page.enter_firstName(config.firstName)
    register_page.enter_lastName(config.lastName)
    register_page.enter_email(register_page.random_email())
    register_page.enter_telephone(config.telephone)
    register_page.enter_password(config.reg_password)
    register_page.confirm_password(config.confirm_password)
    register_page.click_newsletter()
    register_page.click_policy()
    register_page.click_continue()
     # Finds div success element and stores in sucess_message variable
    wait=WebDriverWait(driver,10)
    success_message = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div#common-success")))
    assert "Your Account Has Been Created" in success_message.text