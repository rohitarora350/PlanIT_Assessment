from selenium.webdriver.common.by import By
from .base_page import BasePage

class ShopPage(BasePage):
    _cart_link = (By.ID, "nav-cart")
    
    def buy_product(self, product_name, quantity):
        for _ in range(quantity):
            self.click_element((By.XPATH, f"//h4[text()='{product_name}']/following-sibling::p/a"))

    def go_to_cart_page(self):
        self.click_element(self._cart_link)