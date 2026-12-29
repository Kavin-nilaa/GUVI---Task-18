"""Step definitions for zen_portal.feature."""
from behave import given, then, when

from utils.config import Config


@given("the user is on the Zen Portal login page")
def open_login_page(context):
    context.login_page.open(Config.URL)


@when("the user logs in with valid credentials")
def login_valid(context):
    context.login_page.login(Config.USERNAME, Config.PASSWORD)


@when("the user logs in with invalid credentials")
def login_invalid(context):
    context.login_page.login(Config.INVALID_USERNAME, Config.INVALID_PASSWORD)


@when("the user enters valid credentials")
def enter_credentials(context):
    context.login_page.enter_username(Config.USERNAME)
    context.login_page.enter_password(Config.PASSWORD)


@when("the user clicks the submit button")
def click_submit(context):
    context.login_page.click_submit()


@when("the user logs out")
def logout(context):
    context.dashboard_page.logout()


@then("the user should reach the dashboard")
def verify_dashboard(context):
    assert context.login_page.has_left_login_page(), "Login did not succeed"


@then("the user should remain on the login page")
def verify_login_rejected(context):
    assert context.login_page.stays_on_login_page(), "Invalid login was accepted"


@then("the username input box should be displayed and enabled")
def verify_username_box(context):
    page = context.login_page
    assert page.is_input_ready(page.USERNAME_INPUT), "Username box not usable"


@then("the password input box should be displayed and enabled")
def verify_password_box(context):
    page = context.login_page
    assert page.is_input_ready(page.PASSWORD_INPUT), "Password box not usable"


@then("the input boxes should accept text")
def verify_inputs_accept_text(context):
    page = context.login_page
    page.enter_username("sample@example.com")
    page.enter_password("sample123")
    username = page.find_visible(page.USERNAME_INPUT).get_attribute("value")
    password = page.find_visible(page.PASSWORD_INPUT).get_attribute("value")
    assert username == "sample@example.com", "Username text not accepted"
    assert password == "sample123", "Password text not accepted"


@then("the submit button should be displayed and enabled")
def verify_submit_button(context):
    button = context.login_page.find_visible(context.login_page.SUBMIT_BUTTON)
    assert button.is_enabled(), "Submit button is disabled"


@then("the user should be back on the login page")
def verify_logged_out(context):
    assert context.login_page.wait_for_url(lambda url: "login" in url), "Logout failed"
    context.login_page.find_visible(context.login_page.USERNAME_INPUT)
