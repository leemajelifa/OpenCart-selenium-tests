from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

class Search_Page:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)
    
    def search_product(self, product):
        self.wait.until(EC.visibility_of_element_located((By.NAME, "search"))).send_keys(product)

    def click_search_button(self):
        # find a button that HAS the class btn-default and button.btn-default is unique enough on that page
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-default"))).click()