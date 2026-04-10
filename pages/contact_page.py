from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class ContactPage(BasePage):

    def go_to_contact(self):
        self.click(By.PARTIAL_LINK_TEXT, "Contact")

    def submit(self):
        self.click(By.XPATH, "//*[@class='btn-contact btn btn-primary']")

    def enter_mandatory_fields(self, name, email, message):
        self.enter_text(By.NAME, "forename", name)
        self.enter_text(By.NAME, "email", email)
        self.enter_text(By.NAME, "message", message)

    def get_success_message(self):
        success_msg = self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "alert-success"))
        )
        return success_msg.text

    def get_error(self, field_id):
        elements = self.driver.find_elements(By.ID, field_id)
        return elements[0].text if elements else ""

    def click_back(self):
        back_btn = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//*[@ng-click='goBack()']"))
        )
        back_btn.click()

        # wait for contact link again (home page loaded)
        self.wait.until(
            EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, "Contact"))
        )