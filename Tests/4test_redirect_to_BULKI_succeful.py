from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import time

driver = webdriver.Chrome()
driver.get("https://stellarburgers.education-services.ru/")   #заходим на стартовую страницу сайта

#задаем ожидание и проверку загрузки страницы через появление текста Булки
WebDriverWait(driver, 5).until(EC.presence_of_element_located((By.XPATH, "//span[text()='Булки']")))

time.sleep(1)
driver.find_element(By.XPATH, "//span[text()='Соусы']/parent::div").click()   #находим вкладку Соусы через локатор //span[text()='Соусы']/parent::div и кликаем

time.sleep(1)
driver.find_element(By.XPATH, "//span[text()='Булки']/parent::div").click()   #находим вкладку Булки через локатор //span[text()='Булки']/parent::div и кликаем

#задаем ожидание и проверку что вкладка Булки стала активной
WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element_attribute((By.XPATH, "//span[text()='Булки']/parent::div"), "class", "tab_tab_type_current"))

#проверяем активность вкладки через наличие в классе tab_tab_type_current
assert "tab_tab_type_current" in driver.find_element(By.XPATH, "//span[text()='Булки']/parent::div").get_attribute("class")

time.sleep(1)
driver.quit()