from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators import StellarBurgersLocators
from urls import Urls

class TestConstructorSauces:

    def test_redirect_to_SAUCES_succeful(self, driver):

        driver.get(Urls.START_PAGE)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(StellarBurgersLocators.SAUCES_TAB))

        driver.find_element(*StellarBurgersLocators.SAUCES_TAB).click()

        WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element_attribute(StellarBurgersLocators.SAUCES_TAB, "class", "tab_tab_type_current"))
        assert "tab_tab_type_current" in driver.find_element(*StellarBurgersLocators.SAUCES_TAB).get_attribute("class")
