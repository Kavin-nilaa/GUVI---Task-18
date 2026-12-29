"""Page object for the Zen Portal dashboard."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Locators and actions available after login."""

    PROFILE_ICON = (By.XPATH, "//*[@id='profile-click-icon']")
    LOGOUT_OPTION = (
        By.XPATH,
        "//*[normalize-space(text())='Log out' or normalize-space(text())='Logout']",
    )

    def close_popup(self):
        """Dismiss a welcome popup, if one is open."""
        try:
            WebDriverWait(self.driver, 3).until(
                lambda d: d.find_elements(By.CSS_SELECTOR, "[role='dialog']")
            )
            self.driver.switch_to.active_element.send_keys(Keys.ESCAPE)
        except TimeoutException:
            pass  # No popup appeared

    def logout(self):
        self.close_popup()
        self.click(self.PROFILE_ICON)
        self.click(self.LOGOUT_OPTION)
