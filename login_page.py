"""Page object for the Zen Portal login page."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Locators and actions of the login page."""

    USERNAME_INPUT = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    def open(self, url):
        self.driver.get(url)
        self.find_visible(self.USERNAME_INPUT)

    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()

    def is_input_ready(self, locator):
        """A field is valid if it is displayed and enabled."""
        element = self.find_visible(locator)
        return element.is_displayed() and element.is_enabled()

    def has_left_login_page(self):
        return self.wait_for_url(lambda url: "login" not in url)

    def stays_on_login_page(self, seconds=5):
        """True if no redirect happens within the given time."""
        try:
            WebDriverWait(self.driver, seconds).until(
                lambda driver: "login" not in driver.current_url
            )
            return False
        except TimeoutException:
            return self.find_visible(self.PASSWORD_INPUT).is_displayed()
