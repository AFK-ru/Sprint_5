from locators import StellarBurgersLocators
from urls import Urls
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import random

class TestRegistration:

    def test_registration_with_correct_data_succeful(self, driver):

        driver.get(Urls.REGISTER_PAGE)
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(StellarBurgersLocators.NAME_FIELD))
        
        email = f"Mikhail_Erofeev_41_{random.randint(100, 999)}@yandex.ru"  #создаем рандомную почту
        
        driver.find_element(*StellarBurgersLocators.NAME_FIELD).send_keys("Mikle")
        driver.find_element(*StellarBurgersLocators.EMAIL_FIELD).send_keys(email)
        driver.find_element(*StellarBurgersLocators.PASSWORD_FIELD).send_keys("qwerty12345")
        
        driver.find_element(*StellarBurgersLocators.REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(Urls.LOGIN_PAGE))

        assert driver.current_url == Urls.LOGIN_PAGE
