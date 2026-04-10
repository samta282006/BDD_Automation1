from selenium.webdriver.common.by import By

class BasePage:

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def click(self, by, locator):
        self.driver.find_element(by, locator).click()

    def enter_text(self, by, locator, text):
        self.driver.find_element(by, locator).send_keys(text)

    def get_text(self, by, locator):
        return self.driver.find_element(by, locator).text

