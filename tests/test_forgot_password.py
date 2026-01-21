from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from utils.config import BASE_URL
from utils.logger import get_logger

logger = get_logger()

def test_forgot_password(driver):
    driver.get(BASE_URL)

    login = LoginPage(driver)
    login.open_forgot_password_page()

    forgot = ForgotPasswordPage(driver)
    forgot.reset_password("Admin")

    assert forgot.is_reset_request_processed()
    logger.info("Forgot password workflow completed successfully")
