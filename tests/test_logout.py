from selenium.webdriver.support import expected_conditions as EC
from locators import Locators


class TestLogout:

    def test_logout(self, authorized_user, wait):
        driver = authorized_user

        wait.until(EC.element_to_be_clickable(
            Locators.PERSONAL_ACCOUNT_BUTTON)).click()

        wait.until(EC.url_contains("/account"))

        wait.until(EC.element_to_be_clickable(
            Locators.LOGOUT_BUTTON)).click()

        wait.until(EC.url_contains("login"))

        assert "login" in driver.current_url