from selenium.webdriver.common.by import By

class LoginPage:
    USERNAME_INPUT = (By.ID, "txt-username")
    PASSWORD_INPUT = (By.ID, "txt-password")
    LOGIN_BUTTON = (By.ID, "btn-login")

    def __init__(self, driver):
        self.driver = driver

    def login(self, username, password):
        self.driver.find_element(*self.USERNAME_INPUT).clear()
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()