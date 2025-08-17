from selenium.webdriver.common.by import By
from .base_page import BasePage

class HomePage(BasePage):
    _contact_link = (By.LINK_TEXT, "Contact")
    _shop_link = (By.LINK_TEXT, "Shop")

    def go_to_contact_page(self):
        self.click_element(self._contact_link)

    def go_to_shop_page(self):
        self.click_element(self._shop_link)