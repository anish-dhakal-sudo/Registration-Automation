from pages.otp_login_page import OtpLoginPage
from pages.otp_signup_page import OtpSignupPage
from pages.otp_verify_page import OtpVerifyPage
from pages.otp_success_page import OtpSuccessPage

from utils.otp_utils import extract_otp


def test_stepper_registration_with_email_otp(driver, mailslurp):
    inbox = mailslurp.create_inbox()
    inbox_id = inbox.id
    email_address = inbox.email_address
    password = "Test@123456"

    try:
        login_page = OtpLoginPage(driver)
        login_page.open()
        login_page.click_create_account()

        signup_page = OtpSignupPage(driver)
        signup_page.signup(email_address, password)

        msg = mailslurp.wait_latest_email(inbox_id=inbox_id, timeout_ms=60000)
        subject = msg.subject or ""
        body = (msg.body or "") + "\n" + (msg.body_excerpt or "")

        otp = extract_otp(subject + "\n" + body, digits=6)

        verify_page = OtpVerifyPage(driver)
        verify_page.verify_otp(otp)

        login_page.login(email_address, password)

        success_page = OtpSuccessPage(driver)
        success_page.assert_success()

    finally:
        try:
            mailslurp.delete_inbox(inbox_id)
        except Exception:
            pass