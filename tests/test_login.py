import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from locators import Locators

TEST_EMAIL = "EvaWunder@yandex.ru"
TEST_PASSWORD = "parol123"

def login(driver, wait, email, password):
    
    email_input = wait.until(EC.visibility_of_element_located(Locators.LOGIN_EMAIL_INPUT))
    email_input.clear()
    email_input.send_keys(email)

    password_input = wait.until(EC.visibility_of_element_located(Locators.LOGIN_PASSWORD_INPUT))
    password_input.clear()
    password_input.send_keys(password)

    login_btn = wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON))
    login_btn.click()

@pytest.mark.parametrize("driver_name", ["chrome", "firefox"])
def test_login_spa(driver, wait, driver_name):
    driver.get("https://stellarburgers.education-services.ru/")

    
    main_login_btn = wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON_MAIN))
    main_login_btn.click()

    login(driver, wait, TEST_EMAIL, TEST_PASSWORD)

    order_button = wait.until(
        EC.text_to_be_present_in_element(
            (By.CSS_SELECTOR, "button.button_button__33qZ0.button_button_type_primary__1O7Bx.button_button_size_large__G21Vg"),
            "Оформить заказ"
        )
    )
    assert order_button, "Пользователь не авторизован после логина: кнопка не изменилась"