import pytest
from pages.login_page import LoginPage
from utils.test_data import login_data
from utils.config import BASE_URL
from utils.logger import get_logger

logger = get_logger()

@pytest.mark.parametrize("username,password,expected", login_data)
def test_login(driver, username, password, expected):
    driver.get(BASE_URL)
    login = LoginPage(driver)
    login.login(username, password)

    if expected:
        logger.info("Valid login successful")
        assert login.is_dashboard_loaded()
    else:
        logger.info("Invalid login attempt")
        if username == "" and password == "":
            assert "auth/login" in driver.current_url
        else:
            assert login.get_error_message()
