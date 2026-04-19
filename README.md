
-Тестовые данные
  логин: Mikhail_Erofeev_41_000@yandex.ru
  пароль: qwertyuiop
  некорректный пароль: qwert

-Описание локаторов

1test_registration_with_correct_data_succeful
    By.CSS_SELECTOR, 'input[type="text"]' поля ввода Имя и Email
    By.CSS_SELECTOR, 'input[type="password"]' поле ввода пароля
    By.XPATH, ".//button[text()='Зарегистрироваться']" кнопка Зарегистрироваться


1test_registration_with_NOcorrect_data_false
    By.CSS_SELECTOR, 'input[type="text"]' поля ввода Имя и Email
    By.CSS_SELECTOR, 'input[type="password"]' поле ввода пароля
    By.XPATH, ".//button[text()='Зарегистрироваться']" кнопка Зарегистрироваться


2test_entry_button_entry_account_succeful
    By.XPATH, ".//button[text()='Войти в аккаунт']"  кнопка Войти в аккаунт
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти


2test_entry_button_forgot_password_succeful
    By.XPATH, "//a[@href='/login']"              кнопка Войти
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти


2test_entry_button_personal_account_succeful
    By.XPATH, "//a[@href='/account']"  кнопка Личный Кабинет
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти


2test_entry_button_register_form_succeful
    By.XPATH, "//a[@href='/login']"              кнопка Войти
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти


3test_exit_from_personal_account_succeful
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти
    By.XPATH, "//a[@href='/account']"  кнопка Личный Кабинет
    By.XPATH, ".//button[text()='Выход']"  кнопка Выход


3test_redirect_button_personal_account_succeful
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти
    By.XPATH, "//a[@href='/account']"  кнопка Личный Кабинет


3test_redirect_personal_account_click_logo_succeful
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти
    By.XPATH, "//a[@href='/account']"  кнопка Личный Кабинет
    By.CSS_SELECTOR, "div[class*='AppHeader_header__logo']"  логотип сайта


3test_redirect_personal_account_to_сonstructor_succeful
    By.CSS_SELECTOR, 'input[type="text"]'        поле email
    By.CSS_SELECTOR, 'input[type="password"]'    поле Пароль
    By.XPATH, ".//button[text()='Войти']"   кнопка Войти
    By.XPATH, "//a[@href='/account']"  кнопка Личный Кабинет
    By.CSS_SELECTOR, "p[class*='AppHeader_header__linkText']"   кнопка Конструктор


4test_redirect_to_BULKI_succeful
    By.XPATH, "//span[text()='Соусы']/parent::div"   вкладка Соусы
    By.XPATH, "//span[text()='Булки']/parent::div"   вкладка Булки

4test_redirect_to_NACHINKI_succeful
    By.XPATH, "//span[text()='Начинки']/parent::div"

4test_redirect_to_SOUSY_succeful
    By.XPATH, "//span[text()='Соусы']/parent::div"   вкладка Соусы
