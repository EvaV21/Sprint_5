from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import Locators

BASE_URL = "https://stellarburgers.education-services.ru/"

TEST_EMAIL = "EvaWunder@yandex.ru"
TEST_PASSWORD = "parol123"


def login(driver, wait):
    email_input = wait.until(
        EC.visibility_of_element_located(Locators.LOGIN_EMAIL_INPUT)
    )
    email_input.clear()
    email_input.send_keys(TEST_EMAIL)

    password_input = wait.until(
        EC.visibility_of_element_located(Locators.LOGIN_PASSWORD_INPUT)
    )
    password_input.clear()
    password_input.send_keys(TEST_PASSWORD)

    login_btn = wait.until(
        EC.element_to_be_clickable(Locators.LOGIN_BUTTON)
    )
    login_btn.click()

    wait.until(EC.url_to_be(BASE_URL))


def test_logout(driver, wait):
    driver.get(BASE_URL)

    wait.until(
        EC.element_to_be_clickable(Locators.LOGIN_BUTTON_MAIN)
    ).click()

    login(driver, wait)

    account_btn = wait.until(
        EC.element_to_be_clickable(Locators.PERSONAL_ACCOUNT_BUTTON)
    )
    driver.execute_script("arguments[0].click();", account_btn)

    wait.until(EC.url_contains("/account"))

    logout_btn = wait.until(
        EC.visibility_of_element_located(Locators.LOGOUT_BUTTON)
    )
    driver.execute_script("arguments[0].click();", logout_btn)

    wait.until(EC.url_contains("login"))
    assert "login" in driver.current_url