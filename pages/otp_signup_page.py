from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils


class OtpSignupPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    def signup(self, username, password):
        username_input = self.wait.visible(
            (By.XPATH, "//input[@name='email']")
        )
        username_input.clear()
        username_input.send_keys(username)

        password_input = self.wait.visible(
            (By.XPATH, "//input[@name='password']")
        )
        password_input.clear()
        password_input.send_keys(password)

        create_account_button = self.wait.clickable(
            (By.CSS_SELECTOR, "button[data-test='sign-up-create-account-button']")
        )
        create_account_button.click()