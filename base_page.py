"""Reusable Selenium actions shared by all page objects."""
from selenium.common.exceptions import (
    ElementClickInterceptedException,
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Parent class: explicit waits and exception handling."""

    def __init__(self, driver, timeout=20):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            timeout,
            ignored_exceptions=[NoSuchElementException, StaleElementReferenceException],
        )

    def find_visible(self, locator):
        """Return the element once it is visible."""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException as error:
            raise TimeoutException(f"Element not visible: {locator}") from error

    def click(self, locator):
        """Click an element, falling back to a JavaScript click if covered."""
        try:
            self.wait.until(EC.element_to_be_clickable(locator)).click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", self.find_visible(locator))
        except TimeoutException as error:
            raise TimeoutException(f"Element not clickable: {locator}") from error

    def type_text(self, locator, text):
        """Clear a field and type into it."""
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def wait_for_url(self, condition):
        """Return True if the URL satisfies the condition before the timeout."""
        try:
            self.wait.until(lambda driver: condition(driver.current_url))
            return True
        except TimeoutException:
            return False
