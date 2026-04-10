from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ShopPage(BasePage):

    def go_to_shop(self):
        self.click(By.LINK_TEXT, "Shop")

    def buy_product(self, name, qty):
        for _ in range(qty):
            xpath = f"//h4[text()='{name}']/..//a[text()='Buy']"
            self.click(By.XPATH, xpath)

    def go_to_cart(self):
        self.click(By.ID, "nav-cart")

    def get_cart_rows(self):
        return self.driver.find_elements(By.XPATH, "//table/tbody/tr")