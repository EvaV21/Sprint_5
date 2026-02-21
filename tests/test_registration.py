import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import Locators
from config import BASE_URL

def login(driver, wait, email, password):
    email_input = wait.until(EC.visibility_of_element_located(Locators.LOGIN_EMAIL_INPUT))
    email_input.clear()
    email_input.send_keys(email)

    password_input = wait.until(EC.visibility_of_element_located(Locators.LOGIN_PASSWORD_INPUT))
    password_input.clear()
    password_input.send_keys(password)

    login_btn = wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON))
    login_btn.click()

    wait.until(EC.visibility_of_element_located(Locators.PERSONAL_ACCOUNT_BUTTON))


def test_register_user(driver, wait, random_email, random_password):
    driver.get(BASE_URL)

    wait.until(EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)).click()

    wait.until(EC.element_to_be_clickable(Locators.REGISTER_LINK)).click()

    wait.until(EC.visibility_of_element_located(Locators.REGISTER_NAME_INPUT)).send_keys("Eva Test")
    wait.until(EC.visibility_of_element_located(Locators.REGISTER_EMAIL_INPUT)).send_keys(random_email)
    wait.until(EC.visibility_of_element_located(Locators.REGISTER_PASSWORD_INPUT)).send_keys(random_password)

    wait.until(EC.element_to_be_clickable(Locators.REGISTER_BUTTON)).click()

    login_button = wait.until(EC.visibility_of_element_located(Locators.LOGIN_BUTTON))
    assert login_button.is_displayed(), "Кнопка 'Войти' не появилась после регистрации"


