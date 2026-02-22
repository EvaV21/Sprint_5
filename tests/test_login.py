from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import Locators
from config import BASE_URL
from data import TEST_EMAIL, TEST_PASSWORD


class TestLogin:

    def login(self, driver, wait):
        wait.until(
            EC.visibility_of_element_located(Locators.LOGIN_EMAIL_INPUT)
        ).send_keys(TEST_EMAIL)

        wait.until(
            EC.visibility_of_element_located(Locators.LOGIN_PASSWORD_INPUT)
        ).send_keys(TEST_PASSWORD)

        wait.until(
            EC.element_to_be_clickable(Locators.LOGIN_BUTTON)
        ).click()

        wait.until(
            EC.text_to_be_present_in_element(
                (By.XPATH, "//button[contains(text(),'Оформить заказ')]"),
                "Оформить заказ"
            )
        )

    def test_login_from_main_button(self, driver, wait):
        driver.get(BASE_URL)

        wait.until(
            EC.element_to_be_clickable(Locators.LOGIN_BUTTON_MAIN)
        ).click()

        self.login(driver, wait)

    def test_login_from_personal_account(self, driver, wait):
        driver.get(BASE_URL)

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        self.login(driver, wait)

    def test_login_from_forgot_password(self, driver, wait):
        driver.get(BASE_URL)

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        wait.until(
            EC.element_to_be_clickable(Locators.FORGOT_PASSWORD_LINK)
        ).click()

        wait.until(
            EC.element_to_be_clickable(Locators.LOGIN_LINK_IN_FORGOT)
        ).click()

        self.login(driver, wait)

    def test_login_from_registration_form(self, driver, wait):
        driver.get(BASE_URL)

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_LINK)
        ).click()

        wait.until(
            EC.element_to_be_clickable(Locators.LOGIN_LINK_IN_REGISTER)
        ).click()

        self.login(driver, wait)