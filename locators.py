from selenium.webdriver.common.by import By

class StellarBurgersLocators:
    NAME_FIELD = (By.XPATH, ".//label[text()='Имя']/following-sibling::input")           # Поле Имя
    EMAIL_FIELD = (By.XPATH, ".//label[text()='Email']/following-sibling::input")        # Поле Email
    PASSWORD_FIELD = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input")    # Поле Пароль

    REGISTER_BUTTON = (By.XPATH, ".//button[text()='Зарегистрироваться']")               # Кнопка Зарегистрироваться
    MAIN_LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти в аккаунт']")                # Кнопка Войти в аккаунт на главной
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")                               # Кнопка Войти на странице входа
    LOGIN_LINK_FORGOT_PASS = (By.XPATH, "//a[@href='/login']")                           # Кнопка Войти на странице восстановления пароля
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")                        # Кнопка Личный Кабинет на стартовой странице
    LOGIN_LINK_REG_PAGE = (By.XPATH, "//a[@href='/login']")                              # Кнопка Войти на странице регистрации
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")                              # Кнопка Выход на странице профиля
    LOGO_BUTTON = (By.CSS_SELECTOR, "div[class*='AppHeader_header__logo']")              # Кнопка Логотипа хэдера
    CONSTRUCTOR_BUTTON = (By.CSS_SELECTOR, "p[class*='AppHeader_header__linkText']")     # Кнопка Конструктор хэдера
    BULKI_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")                         # Вкладка Булки
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")                        # Вкладка Соусы
    NACHINKI_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")                    # Вкладка Начинки
