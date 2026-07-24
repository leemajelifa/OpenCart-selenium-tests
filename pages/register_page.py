from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import random


class Register_Page:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver, 10)
    
    def random_email(self):
        return "test"+ str(random.randint(1000,9999))+"@gmail.com"

    def navigate_to_register(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[title='My Account']"))).click()
        self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Register"))).click()

    def enter_firstName(self, firstName):
         self.wait.until(EC.presence_of_element_located((By.ID, "input-firstname"))).send_keys(firstName)

    def enter_lastName(self, lastName):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-lastname"))).send_keys(lastName)

    def enter_email(self, e_mail):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys(e_mail)

    def enter_telephone(self, telephone):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-telephone"))).send_keys(telephone)

    def enter_password(self, reg_password):
        self.wait.until(EC.presence_of_element_located((By.NAME, "password"))).send_keys(reg_password)

    def confirm_password(self, confirm_password):
        self.wait.until(EC.presence_of_element_located((By.NAME, "confirm"))).send_keys(confirm_password)

    def click_newsletter(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='0']"))).click()

    def click_policy(self):
        self.wait.until(EC.element_to_be_clickable((By.NAME, "agree"))).click()

    def click_continue(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='Continue']"))).click()
    
    