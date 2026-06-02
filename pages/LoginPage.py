from pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class LoginPageLocators:
    LOGIN_FIELD_EMAIL = (BY.ID, 'field_email') #//*[@id="field_email"]
    LOGIN_FIELD_PASSWORD = (BY.ID, 'field_password')
    LOGIN_BUTTON_SIGN_IN = (BY.XPATH, '//*[@data-test-id="enter-action"]') #//*[@data-l="t,sign_in"]
    LOGIN_BUTTON_NOT_SIGN_IN = (BY.XPATH,'//*[@aria-label="Не получается войти?"]')
    #Кнопка "Не получается войти"
    REGISTRATION_BUTTON = (BY.XPATH,'//*[@data-l="t,register"]')
    #Кнопка"Зарегистрироваться"

    VK_ICON = (By.XPATH, '//*[@class="i ic social-icon __s __vk_id"]')
    EMAIL_ICON = (By.XPATH, '//*[@class="i ic social-icon __s __mailru"]')
    YANDEX_ICON = (By.XPATH, '//*[@class="i ic social-icon __s __mailru"]')

    class LoginPageHelper:
    pass
