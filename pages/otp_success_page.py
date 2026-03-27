from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils


class OtpSuccessPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    def assert_success(self):
        success_text = self.wait.visible(
            (By.XPATH, "//h1[contains(., 'Welcome')]")
        )
        assert success_text.is_displayed(), "Success page was not displayed."