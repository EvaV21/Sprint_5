from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from config import BASE_URL
import pytest
import random


class TestRegistration:

    def test_register_user(self, driver, wait, random_user):
        email, password = random_user

        driver.get(BASE_URL)

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_LINK)
        ).click()

        wait.until(
            EC.visibility_of_element_located(Locators.REGISTER_NAME_INPUT)
        ).send_keys("Eva Test")

        wait.until(
            EC.visibility_of_element_located(Locators.REGISTER_EMAIL_INPUT)
        ).send_keys(email)

        wait.until(
            EC.visibility_of_element_located(Locators.REGISTER_PASSWORD_INPUT)
        ).send_keys(password)

        wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_BUTTON)
        ).click()

        login_button = wait.until(
            EC.visibility_of_element_located(Locators.LOGIN_BUTTON)
        )

        assert login_button.is_displayed()

    def test_register_with_invalid_password(self, driver, wait, random_user):
        email, _ = random_user

        driver.get(BASE_URL)

        wait.until(
            EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
        ).click()

        wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_LINK)
        ).click()

        wait.until(
            EC.visibility_of_element_located(Locators.REGISTER_NAME_INPUT)
        ).send_keys("Eva Test")

        wait.until(
            EC.visibility_of_element_located(Locators.REGISTER_EMAIL_INPUT)
        ).send_keys(email)

        wait.until(
            EC.visibility_of_element_located(Locators.REGISTER_PASSWORD_INPUT)
        ).send_keys("123")

        wait.until(
            EC.element_to_be_clickable(Locators.REGISTER_BUTTON)
        ).click()

        error = wait.until(
            EC.visibility_of_element_located(Locators.PASSWORD_ERROR)
        )

        assert error.is_displayed()