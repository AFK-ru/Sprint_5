from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import time

driver = webdriver.Chrome()
driver.get("https://stellarburgers.education-services.ru/")  #заходим на стартовую страницу сайта

time.sleep(2)

driver.find_element(By.XPATH, ".//button[text()='Войти в аккаунт']").click()   #находим кнопку Войти в аккаунт по локатору .//button[text()='Войти в аккаунт']

#задаем ожидание и проверку успешного перехода на страницу входа
WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/login"))

driver.find_element(By.CSS_SELECTOR, 'input[type="text"]').send_keys("Mikhail_Erofeev_41_000@yandex.ru") #находим поле email по локатору input[type="text"]
driver.find_element(By.CSS_SELECTOR, 'input[type="password"]').send_keys("qwertyuiop")                   #находим поле пароль по локатору input[type="password"]

time.sleep(2)

driver.find_element(By.XPATH, ".//button[text()='Войти']").click()    #находим кнопку Войти по локатору .//button[text()='Войти'] и кликаем

#задаем ожидание и проверку перехода на стартовую страницу
WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))

time.sleep(2)
driver.quit()