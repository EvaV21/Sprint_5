import pytest
import random
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from config import BASE_URL
from locators import Locators
from data import TEST_EMAIL, TEST_PASSWORD


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Choose browser: chrome or firefox"
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError("Browser not supported")

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)


@pytest.fixture
def authorized_user(driver, wait):
    driver.get(BASE_URL)

    wait.until(EC.element_to_be_clickable(Locators.LOGIN_BUTTON_MAIN)).click()

    wait.until(EC.visibility_of_element_located(
        Locators.LOGIN_EMAIL_INPUT)).send_keys(TEST_EMAIL)

    wait.until(EC.visibility_of_element_located(
        Locators.LOGIN_PASSWORD_INPUT)).send_keys(TEST_PASSWORD)

    wait.until(EC.element_to_be_clickable(
        Locators.LOGIN_BUTTON)).click()

    wait.until(EC.url_to_be(BASE_URL))
    return driver

@pytest.fixture
def random_user():
    number = random.randint(100, 999)
    email = f"eva_test_17_{number}@yandex.ru"
    password = f"Pass{random.randint(100000, 999999)}"
    return email, password