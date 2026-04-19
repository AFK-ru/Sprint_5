from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import time

driver = webdriver.Chrome()
driver.get("https://stellarburgers.education-services.ru/login")   #заходим на страницу входа

time.sleep(2)

driver.find_element(By.CSS_SELECTOR, 'input[type="text"]').send_keys("Mikhail_Erofeev_41_000@yandex.ru")   #находим поле email по локатору input[type="text"]
driver.find_element(By.CSS_SELECTOR, 'input[type="password"]').send_keys("qwertyuiop")                     #находим поле пароль по локатору input[type="password"]

time.sleep(2)

driver.find_element(By.XPATH, ".//button[text()='Войти']").click()   #находим кнопку Войти по локатору .//button[text()='Войти'] и кликаем

#задаем ожидание и проверку перехода на стартовую страницу
WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))

time.sleep(2)

driver.find_element(By.XPATH, "//a[@href='/account']").click()   #находим кнопку Личный Кабинет по локатору //a[@href='/account'] и кликаем

#задаем ожидание и проверку перехода на страницу профиля в личном кабинете
WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/account/profile"))

time.sleep(2)
driver.find_element(By.CSS_SELECTOR, "p[class*='AppHeader_header__linkText']").click() #находим кнопку Конструктор по локатору p[class*='AppHeader_header__linkText'] и кликаем

#задаем ожидание и проверку перехода на стартовую страницу
WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))

time.sleep(2)
driver.quit()