from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import StellarBurgersLocators
from urls import Urls

class TestLoginFromForgotPassword:
    def test_entry_button_forgot_password_succeful(self, driver):
        
        driver.get(Urls.FORGOT_PASSWORD_PAGE)
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(StellarBurgersLocators.LOGIN_LINK_FORGOT_PASS))
        
        driver.find_element(*StellarBurgersLocators.LOGIN_LINK_FORGOT_PASS).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(StellarBurgersLocators.EMAIL_FIELD))

        driver.find_element(*StellarBurgersLocators.EMAIL_FIELD).send_keys("Mikhail_Erofeev_41_000@yandex.ru")
        driver.find_element(*StellarBurgersLocators.PASSWORD_FIELD).send_keys("qwertyuiop")

        driver.find_element(*StellarBurgersLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.url_contains(Urls.START_PAGE))

        assert Urls.START_PAGE in driver.current_url
