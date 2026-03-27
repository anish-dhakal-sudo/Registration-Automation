import os
import pytest
import allure

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from utils.mailslurp_utils import MailSlurp


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver
    driver.quit()


@pytest.fixture
def mailslurp():
    return MailSlurp()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        driver = item.funcargs.get("driver", None)

        if driver and report.failed:
            os.makedirs("screenshots", exist_ok=True)

            screenshot_path = os.path.join("screenshots", f"{item.name}.png")
            driver.save_screenshot(screenshot_path)

            with open(screenshot_path, "rb") as image_file:
                allure.attach(
                    image_file.read(),
                    name=f"{item.name}_failure_screenshot",
                    attachment_type=allure.attachment_type.PNG
                )