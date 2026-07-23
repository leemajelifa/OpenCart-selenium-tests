from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class Add_To_Cart_Page:
    def __init__(self, driver):
        self.drvier=driver
        self.wait=WebDriverWait(driver,10)
    def click_product(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "img.img-responsive"))).click()
    def click_add_to_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary.btn-lg"))).click()

    # there are multiple buttons in div.button-group so we need to go inside and target the icon i.fa-shopping-cart which is unique
    # self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "div.button-group button:first-child"))).click()
    