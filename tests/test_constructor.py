from selenium.webdriver.support import expected_conditions as EC
from locators import Locators
from config import BASE_URL


class TestConstructor:

    def click_tab(self, driver, wait, locator):
        tab = wait.until(EC.element_to_be_clickable(locator))
        driver.execute_script("arguments[0].click();", tab)
        return tab

    def test_switch_to_sauces(self, driver, wait):
        driver.get(BASE_URL)

        tab = self.click_tab(driver, wait, Locators.SAUCES_TAB)
        parent = tab.find_element("xpath", "..")

        assert "current" in parent.get_attribute("class")

    def test_switch_to_fillings(self, driver, wait):
        driver.get(BASE_URL)

        tab = self.click_tab(driver, wait, Locators.FILLINGS_TAB)
        parent = tab.find_element("xpath", "..")

        assert "current" in parent.get_attribute("class")

    def test_switch_to_buns(self, driver, wait):
        driver.get(BASE_URL)
        
        self.click_tab(driver, wait, Locators.SAUCES_TAB)

        tab = self.click_tab(driver, wait, Locators.BUNS_TAB)
        parent = tab.find_element("xpath", "..")

        assert "current" in parent.get_attribute("class")