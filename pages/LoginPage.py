from pages.BasePage import BasePage
from selenium.webdriver.common.by import By

class LoginPageLocators:
    LOGIN_FIELD_EMAIL = (BY.XPATH, '//field_email') #//*[@id="field_email"]
    LOGIN_FIELD_PASSWORD = (BY.XPATH, '//*[@id="field_password"]')
    LOGIN_BUTTON_SIGN_IN = (BY.XPATH, '//*[@id="tabpanel-login-7001393826"]/vkid-form-adapter/div/div/div/div[1]/form/button/span')
    #Кнопка "Войти". На лекции был такой вариант//*[@data-l="t,sign_in"]
    LOGIN_BUTTON_NOT_SIGN_IN = (BY.XPATH,'//*[@id="tabpanel-login-9169391483"]/vkid-form-adapter/div/div/div/div[3]/button/span/span')
    #Кнопка "Не получается войти"
    LOGIN_BUTTON_SIGN_UP = (BY.XPATH,'//*[@id="tabpanel-login-9500333541"]/vkid-form-adapter/div/div/div/div[3]/button/span')
    #Кнопка"Зарегистрироваться"

    class LoginPageHelper:
    pass
