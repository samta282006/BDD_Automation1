from utils.driver_factory import get_driver
from selenium.webdriver.support.ui import WebDriverWait

def before_all(context):
    context.driver = get_driver()
    context.wait = WebDriverWait(context.driver, 10)


def before_feature(context, feature):
    print("\n" + "="*60)
    print(f"STARTING: {feature.name}")
    print("="*60)


def after_feature(context, feature):
    print("\n" + "-"*60)
    print(f"COMPLETED: {feature.name}")
    print("-"*60)


def after_all(context):
    context.driver.quit()