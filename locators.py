from selenium.webdriver.common.by import By


class Locators:
    # Главная страница
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    PERSONAL_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "a[href='/account']")
    LOGO = (By.CSS_SELECTOR, "div.AppHeader_header__logo__2D0X2 a")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")

    # Регистрация / Вход
    REGISTER_LINK = (By.LINK_TEXT, "Зарегистрироваться")
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, "Восстановить пароль")
    # Внутри формы регистрации
    LOGIN_LINK_IN_REGISTER = (By.LINK_TEXT, "Войти")

    # Внутри формы восстановления
    LOGIN_LINK_IN_FORGOT = (By.LINK_TEXT, "Войти")

    # Поля регистрации
    REGISTER_NAME_INPUT = (By.XPATH, "(//input[@type='text'])[1]")
    REGISTER_EMAIL_INPUT = (By.XPATH, "(//input[@type='text'])[2]")
    REGISTER_PASSWORD_INPUT = (By.NAME, "Пароль")
    REGISTER_BUTTON = (By.XPATH, "//button[normalize-space()='Зарегистрироваться']")

    # Логин
    LOGIN_EMAIL_INPUT = (By.XPATH, "//input[@type='text']")
    LOGIN_PASSWORD_INPUT = (By.NAME, "Пароль")
    LOGIN_BUTTON = (By.XPATH, "//button[normalize-space()='Войти']")

    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(),'Некорректный пароль')]")

    # Личный кабинет
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(),'Выход')]")

    # Конструктор
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")

    # Overlay
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")