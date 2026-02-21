import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from generators import generate_email, generate_password  # импортируем твои функции генерации

# Фикстура для браузера
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.maximize_window()
    yield driver
    driver.quit()

# Фикстура для WebDriverWait
@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 10)

# Фикстура с реальным email
@pytest.fixture
def test_email():
    return "EvaWunder@yandex.ru"

# Фикстура с реальным паролем
@pytest.fixture
def test_password():
    return "parol123"

@pytest.fixture
def random_email():
    return generate_email()

@pytest.fixture
def random_password():
    return generate_password()
