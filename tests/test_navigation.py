from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from config import BASE_URL


class TestNavigation:

    def test_go_to_personal_account(self, authorized_user, wait):
        driver = authorized_user

        wait.until(
            EC.invisibility_of_element_located(Locators.MODAL_OVERLAY)
        )

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        wait.until(EC.url_contains("/account"))

        assert "/account" in driver.current_url


    def test_go_to_constructor_via_button(self, authorized_user, wait):
        driver = authorized_user

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        wait.until(EC.url_contains("/account"))

        wait.until(
            EC.element_to_be_clickable(Locators.CONSTRUCTOR_BUTTON)
        ).click()

        wait.until(EC.url_to_be(BASE_URL))

        assert driver.current_url == BASE_URL


    def test_go_to_constructor_via_logo(self, authorized_user, wait):
        driver = authorized_user

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        wait.until(EC.url_contains("/account"))

        wait.until(
            EC.element_to_be_clickable(Locators.LOGO)
        ).click()

        wait.until(EC.url_to_be(BASE_URL))

        assert driver.current_url == BASE_URL