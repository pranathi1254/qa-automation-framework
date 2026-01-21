from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ForgotPasswordPage:
    USERNAME = (By.NAME, "username")
    RESET_BTN = (By.CSS_SELECTOR, "button[type='submit']")

    def __init__(self, driver):
        self.driver = driver

    def reset_password(self, username):
        WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(self.USERNAME)
        ).send_keys(username)

        self.driver.find_element(*self.RESET_BTN).click()

    def is_reset_request_processed(self):
        try:
            WebDriverWait(self.driver, 10).until(
                lambda d: "requestPasswordResetCode" not in d.current_url
            )
            return True
        except:
            return False
