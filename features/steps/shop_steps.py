import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from behave import when, then
from pages.shop_page import ShopPage
from utils.test_data import test_data_TC3

@when("I go to shop page")
def go_shop(context):
    context.page = ShopPage(context.driver, context.wait)
    context.page.go_to_shop()
    time.sleep(5)  # small wait to ensure page loads

@when("I buy products")
def buy_products(context):
    for item in test_data_TC3:
        context.page.buy_product(item["product_name"], item["quantity"])
        time.sleep(3)

@when("I go to cart page")
def go_cart(context):
    context.page.go_to_cart()
    time.sleep(5)  # wait for cart page to load

@then("I verify product subtotal")
def verify_subtotal(context):
    rows = context.page.get_cart_rows()
    for row in rows:
        product_name = row.find_element(By.XPATH, "./td[1]").text
        price = float(row.find_element(By.XPATH, "./td[2]").text.replace("$", ""))
        qty = int(row.find_element(By.XPATH, "./td[3]/input").get_attribute("value"))
        subtotal = float(row.find_element(By.XPATH, "./td[4]").text.replace("$", ""))

        expected_subtotal = round(price * qty, 2)
        if round(subtotal, 2) == expected_subtotal:
            print(f"{product_name} subtotal correct: {subtotal}")
        else:
            print(f"{product_name} subtotal mismatch! Expected: {expected_subtotal}, Actual: {subtotal}")
        time.sleep(0.5)

@then("I verify total equals sum of subtotals")
def verify_total(context):
    rows = context.page.get_cart_rows()
    total_calc = sum(float(r.find_element(By.XPATH, "./td[4]").text.replace("$", "")) for r in rows)

    # Wait for total element to appear
    total_element = context.page.wait.until(
        EC.visibility_of_element_located((By.XPATH, "//strong[contains(text(),'Total')]"))
    )
    total_text = total_element.text
    total = float(total_text.replace("Total: ", "").replace("$", ""))

    if round(total, 2) == round(total_calc, 2):
        print(f"Verify Total cost and it is correct: {total}")
    else:
        print(f"Verify Total cost mismatch! Expected: {total_calc}, Actual: {total}")