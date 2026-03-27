from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils


class OtpLoginPage:
    URL = "https://playground.mailslurp.com"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    def open(self):
        self.driver.get(self.URL)

    def click_create_account(self):
        create_account_link = self.wait.clickable(
            (By.CSS_SELECTOR, "a[data-test='sign-in-create-account-link']")
        )
        create_account_link.click()

    def login(self, username, password):
        username_input = self.wait.visible(
            (By.XPATH, "//input[@placeholder='Enter your username']")
        )
        username_input.clear()
        username_input.send_keys(username)

        password_input = self.wait.visible(
            (By.XPATH, "//input[@placeholder='Enter your password']")
        )
        password_input.clear()
        password_input.send_keys(password)

        sign_in_button = self.wait.clickable(
            (By.CSS_SELECTOR, "button[data-test='sign-in-sign-in-button']")
        )
        sign_in_button.click()