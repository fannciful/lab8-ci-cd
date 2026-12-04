from behave import given, when, then  # pylint: disable=import-error
from pages.login_page import LoginPage


@given('the login page is open')
def open_login(context):
    context.page = LoginPage(context.driver)
    context.page.open()


@when('I log in as "{username}" with password "{password}"')
def login(context, username, password):
    context.page.login(username, password)


@then('the products page is displayed')
def check_products(context):
    assert context.page.products_visible()


@then('the error contains "{message}"')
def check_error(context, message):
    assert message in context.page.error_message()
