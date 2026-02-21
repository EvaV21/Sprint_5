from selenium.webdriver.common.by import By

class Locators:
    # Главная страница
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    PERSONAL_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "a[href='/account']")
    
    # Регистрация / Вход
    REGISTER_LINK = (By.LINK_TEXT, "Зарегистрироваться")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")
    
    # Поля формы регистрации
    REGISTER_NAME_INPUT = (By.XPATH, "(//input[@type='text'])[1]")  # Имя
    REGISTER_EMAIL_INPUT = (By.XPATH, "(//input[@type='text'])[2]")  # Email
    REGISTER_PASSWORD_INPUT = (By.NAME, "Пароль")
    REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Зарегистрироваться']")

    # Логин
    LOGIN_EMAIL_INPUT = (By.XPATH, "//input[@type='text']")  # Поле email на странице логина
    LOGIN_PASSWORD_INPUT = (By.NAME, "Пароль")  # Поле пароля на странице логина
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")  # Кнопка "Войти"

    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(),'Некорректный пароль')]")

    # Личный кабинет
    PROFILE_HEADER = (By.CSS_SELECTOR, "div.profile-header")  # Уникальный элемент ЛК
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(),'Выход')]")

    # Конструктор
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")