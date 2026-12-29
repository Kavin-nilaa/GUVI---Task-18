"""Behave hooks: browser setup, teardown and failure screenshots."""
import allure
from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.common.exceptions import WebDriverException

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.config import Config


def before_all(context):
    if not (Config.USERNAME and Config.PASSWORD):
        raise RuntimeError("Set ZEN_USERNAME and ZEN_PASSWORD in the .env file")


def before_scenario(context, scenario):
    """Start a fresh browser for every scenario."""
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-notifications")
    if Config.HEADLESS:
        options.add_argument("--headless=new")
    context.driver = webdriver.Chrome(options=options)
    context.login_page = LoginPage(context.driver, Config.TIMEOUT)
    context.dashboard_page = DashboardPage(context.driver, Config.TIMEOUT)


def after_step(context, step):
    """Attach a screenshot to the Allure report when a step fails."""
    if step.status == "failed":
        try:
            allure.attach(
                context.driver.get_screenshot_as_png(),
                name="failure_screenshot",
                attachment_type=AttachmentType.PNG,
            )
        except WebDriverException as error:
            print(f"Could not take screenshot: {error.msg}")


def after_scenario(context, scenario):
    driver = getattr(context, "driver", None)
    if driver:
        driver.quit()
