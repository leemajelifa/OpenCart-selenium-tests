from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Login_Page:
    def __init__(self, driver):
        self.driver=driver
        # self.wait is not a parameter -it means this driver object will also have a wait object attached to it
        self.wait=WebDriverWait(driver,10)

    def navigate_to_login(self):
        # self here means this objects method(driver)
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "a[title= 'My Account']"))).click()
        self.wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Login"))).click()
    
    def enter_email(self,email):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-email"))).send_keys(email)
    def enter_password(self,password):
        self.wait.until(EC.presence_of_element_located((By.ID, "input-password"))).send_keys(password)
    def click_login_button(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "[value='Login']"))).click()
    