from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.wait_utils import wait_for_element

class LoginPage:
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MSG = (By.CSS_SELECTOR, "p.oxd-alert-content-text")
    FORGOT_PASSWORD = (By.XPATH, "//p[contains(text(),'Forgot')]")
    DASHBOARD_HEADER = (By.XPATH, "//h6[text()='Dashboard']")

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password):
        wait_for_element(self.driver, self.USERNAME).clear()
        self.driver.find_element(*self.USERNAME).send_keys(username)

        self.driver.find_element(*self.PASSWORD).clear()
        self.driver.find_element(*self.PASSWORD).send_keys(password)

        self.driver.find_element(*self.LOGIN_BTN).click()

    def get_error_message(self):
        return wait_for_element(self.driver, self.ERROR_MSG).text

    def open_forgot_password_page(self):
        self.driver.get(
        "https://opensource-demo.orangehrmlive.com/web/index.php/auth/requestPasswordResetCode"
    )


    def is_dashboard_loaded(self):
        try:
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(self.DASHBOARD_HEADER)
            )
            return True
        except:
            return False
