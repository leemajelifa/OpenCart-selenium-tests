import pytest
from selenium import webdriver
from pages.login_page import Login_Page
import config

def test_login(driver):
    login_page=Login_Page(driver)
    driver.get(config.URL)
    login_page.navigate_to_login()
    login_page.enter_email(config.email)
    login_page.enter_password(config.password)
    login_page.click_login_button()
    assert "My Account" in driver.title

    



