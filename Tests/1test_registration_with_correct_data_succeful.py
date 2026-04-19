from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import random
import time

email = f"Mikhail_Erofeev_41_{random.randint(100, 999)}@yandex.ru"  #создаем рандомную почту
driver = webdriver.Chrome()
driver.get("https://stellarburgers.education-services.ru/register")   #переходим на страницу регистрации

inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')  #находим поля ввода по локатору input[type="text"]
inputs[0].send_keys("Mikle")   #обозначаем поле Имя как первое и вводим данные
inputs[1].send_keys(email)     #обозначаем поле email как второе и вводим данные
driver.find_element(By.CSS_SELECTOR, 'input[type="password"]').send_keys("qwertyqwerty")  #находим поле пароль по локатору input[type="password"]
driver.find_element(By.XPATH, ".//button[text()='Зарегистрироваться']").click()           #находим кнопку зарегистрироваться по локатору .//button[text()='Зарегистрироваться'] и кликаем

#задаем ожидание и проверку успешного перехода на страницу входа
WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/login"))

driver.get("https://stellarburgers.education-services.ru/register")    #переходим на страницу регистрации для повторной проверки

inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')   #находим поля ввода по локатору input[type="text"]
inputs[0].send_keys("Mikle")    #обозначаем поле Имя как первое и вводим данные
inputs[1].send_keys(email)      #обозначаем поле email как второе и вводим данные
driver.find_element(By.CSS_SELECTOR, 'input[type="password"]').send_keys("qwertyqwerty")   #находим поле пароль по локатору input[type="password"]
driver.find_element(By.XPATH, ".//button[text()='Зарегистрироваться']").click()            #находим кнопку зарегистрироваться по маршруту и кликаем

#задаем ожидание и проверку что мы остаемся на странице регистрации 
WebDriverWait(driver, 5).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/register"))

time.sleep(2)
driver.quit()
