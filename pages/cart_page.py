
from selenium.webdriver.common.by import By
from .base_page import BasePage

class CartPage(BasePage):

    total_price = (By.CSS_SELECTOR, ".total")
  
    product_name_xpath = "//td[normalize-space()='{}']"
    
    def product_price(self, product_name):
 
        price_locator = (By.XPATH, f"{self.product_name_xpath.format(product_name)}/following-sibling::td[1]")
        price_text = self.get_text(price_locator).replace("$", "")
        return float(price_text)

    def product_subtotal(self, product_name):
 
        subtotal_locator = (By.XPATH, f"{self.product_name_xpath.format(product_name)}/following-sibling::td[3]")
        subtotal_text = self.get_text(subtotal_locator).replace("$", "")
        return float(subtotal_text)

    def total_price(self):
        
        total_text = self.get_text(self.total_price).replace("Total: ", "")
        return float(total_text)