from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select
import time

class Check_Out_Page:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)
    def click_shopping_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "i.fa-shopping-cart"))).click()
    def click_check_out(self):
        self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Checkout"))).click()
        #Entering billing details
        # if want to enter new address instead of existing address
    def click_new_address(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='new']"))).click()
    def enter_firstname(self,firstname):
        self.wait.until(EC.visibility_of_element_located((By.ID, "input-payment-firstname"))).send_keys(firstname)
    def enter_lastname(self,lastname):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-payment-lastname"))).send_keys(lastname)
    def enter_address(self, address):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-payment-address-1"))).send_keys(address)
    def enter_city(self,city):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-payment-city"))).send_keys(city)
    def enter_postcode(self,postcode):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-payment-postcode"))).send_keys(postcode)
    def enter_country(self,country):
        select= Select(self.wait.until(EC.presence_of_element_located((By.ID, "input-payment-country"))))
        select.select_by_visible_text(country)
        time.sleep(2)
    def enter_region(self,region):
        select=Select(self.wait.until(EC.presence_of_element_located((By.ID, "input-payment-zone"))))
        select.select_by_visible_text(region)
    def continue_billing_details(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "button-payment-address"))).click()
    # not required as it auto takes saved address
    def delivery_details(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "shipping-existing"))).click()
    def continue_delivery_details(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "button-shipping-address"))).click()
    def continue_delivery_method(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "button-shipping-method"))).click()
    def click_terms_conditions(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='1']"))).click()
    def continue_payment_method(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "button-payment-method"))).click()
    def confirm_order(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "button-confirm"))).click()
    def success_continue(self):
        self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Continue"))).click()
