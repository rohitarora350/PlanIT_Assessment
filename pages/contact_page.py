from selenium.webdriver.common.by import By
from .base_page import BasePage

class ContactPage(BasePage):
    submit_button = (By.LINK_TEXT, "Submit")
    forename_field = (By.ID, "forename")
    email_field = (By.ID, "email")
    message_field = (By.ID, "message")
    forename_error = (By.ID, "forename-err")
    email_error = (By.ID, "email-err")
    message_error = (By.ID, "message-err")
    success_message = (By.CSS_SELECTOR, ".alert-success")
    top_error_message = (By.CSS_SELECTOR, ".alert-error")

    def click_submit_button(self):
        self.click_element(self.submit_button)

    def populate_mandatory_fields(self, forename, email, message):
        self.enter_text(self.forename_field, forename)
        self.enter_text(self.email_field, email)
        self.enter_text(self.message_field, message)

    def get_forename_error(self):
        return self.get_text(self.forename_error)

    def get_email_error(self):
        return self.get_text(self.email_error)

    def get_message_error(self):
        return self.get_text(self.message_error)

    def get_success_message(self):
        return self.get_text(self.success_message)

    def get_top_error_message(self):
        return self.get_text(self.top_error_message)

    def is_error_present(self):
        try:
            self.find_element(self.top_error_message)
            return True
        except:
            return False