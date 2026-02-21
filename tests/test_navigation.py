import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from locators import Locators
from config import BASE_URL

OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")


def login(driver, wait, test_email, test_password):
    email_input = wait.until(
        EC.visibility_of_element_located(Locators.LOGIN_EMAIL_INPUT)
    )
    email_input.clear()
    email_input.send_keys(test_email)

    password_input = wait.until(
        EC.visibility_of_element_located(Locators.LOGIN_PASSWORD_INPUT)
    )
    password_input.clear()
    password_input.send_keys(test_password)

    login_btn = wait.until(
        EC.element_to_be_clickable(Locators.LOGIN_BUTTON)
    )
    login_btn.click()

    wait.until(EC.url_to_be(BASE_URL))


def test_go_to_personal_account(driver, wait, test_email, test_password):
    driver.get(BASE_URL)

    wait.until(
        EC.element_to_be_clickable(Locators.LOGIN_BUTTON_MAIN)
    ).click()

    login(driver, wait, test_email, test_password)

    wait.until(EC.invisibility_of_element_located(OVERLAY))

    account_btn = wait.until(
        EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
    )
    driver.execute_script("arguments[0].click();", account_btn)

    wait.until(EC.url_contains("/account"))

    assert "/account" in driver.current_url