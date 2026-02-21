from selenium.webdriver.support import expected_conditions as EC
from locators import Locators

BASE_URL = "https://stellarburgers.education-services.ru/"

def click_tab(driver, wait, locator):
    tab = wait.until(EC.element_to_be_clickable(locator))
    driver.execute_script("arguments[0].click();", tab)
    return tab

def test_switch_to_sauces(driver, wait):
    driver.get(BASE_URL)

    tab = click_tab(driver, wait, Locators.SAUCES_TAB)

    parent = tab.find_element("xpath", "..")
    assert "current" in parent.get_attribute("class")


def test_switch_to_fillings(driver, wait):
    driver.get(BASE_URL)

    tab = click_tab(driver, wait, Locators.FILLINGS_TAB)

    parent = tab.find_element("xpath", "..")
    assert "current" in parent.get_attribute("class")


def test_switch_to_buns(driver, wait):
    driver.get(BASE_URL)

    tab = click_tab(driver, wait, Locators.BUNS_TAB)

    parent = tab.find_element("xpath", "..")
    assert "current" in parent.get_attribute("class")