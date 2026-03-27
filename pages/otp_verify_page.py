from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils


class OtpVerifyPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    def verify_otp(self, otp):
        otp_input = self.wait.visible(
            (By.NAME, "code")
        )
        otp_input.clear()
        otp_input.send_keys(otp)

        verify_button = self.wait.clickable(
            (By.CSS_SELECTOR, "button[data-test='confirm-sign-up-confirm-button']")
        )
        verify_button.click()