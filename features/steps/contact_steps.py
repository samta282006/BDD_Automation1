import time

from behave import given, when, then
from pages.contact_page import ContactPage
from utils.test_data import test_data_TC1

@given("I open the home page")
def open_home(context):
    context.driver.get("http://jupiter.cloud.planittesting.com")
    context.page = ContactPage(context.driver, context.wait)

@when("I navigate to contact page")
def go_contact(context):
    context.page.go_to_contact()
    time.sleep(5)

@when("I click submit button")
def click_submit(context):
    context.page.submit()
    time.sleep(7)

@then("I should see error messages")
def verify_errors(context):

    fields = [
        ("forename-err", "Forename"),
        ("email-err", "Email"),
        ("message-err", "Message")
    ]

    for field_id, field_name in fields:
        error_text = context.page.get_error(field_id)

        if error_text != "":
            print(f"Error displayed for {field_name}: {error_text}")
        else:
            print(f"No error displayed for {field_name}")

@when("I enter mandatory fields")
def fill_fields(context):
    data = test_data_TC1
    context.page.enter_mandatory_fields(data["name"], data["email"], data["message"])

@then("error messages should disappear")
def errors_disappear(context):

    fields = [
        ("forename-err", "Forename"),
        ("email-err", "Email"),
        ("message-err", "Message")
    ]

    for field_id, field_name in fields:
        error_text = context.page.get_error(field_id)

        if error_text == "":
            print(f"Error cleared for {field_name} once user enter {field_name} field ")
        else:
            print(f"Error still present for {field_name}: {error_text}")

@when('I enter "{name}" "{email}" "{message}"')
def fill_multiple(context, name, email, message):
    context.page.enter_mandatory_fields(name, email, message)

@then('I should see success message for "{name}"')
def verify_success(context, name):
    msg = context.page.get_success_message()
    expected_substring = f"Thanks {name}"
    if expected_substring in msg:
        print(f"Success message validated: {msg}")
    else:
        print(f"Validation failed! Actual message: {msg}")

@then("I click back button")
def go_back(context):
    context.page.click_back()
    time.sleep(3)
