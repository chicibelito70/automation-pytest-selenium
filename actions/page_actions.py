from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from screenshot_utils import take_screenshot

# Localizadores
class Locators:
    @classmethod
    def YOUTUBE_SEARCH_BOX(cls):
        return (By.NAME, "search_query")

    @classmethod
    def GOOGLE_SEARCH_BOX(cls):
        return (By.NAME, "q")

# Actions
class Actions:
    def __init__(self, driver):
        self.driver = driver

    def enter_text(self, locator, text):
        try:
            element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(text)
            take_screenshot(self.driver, "enter_text")
        except (TimeoutException, NoSuchElementException):
            print(f"No se pudo escribir en el elemento: {locator}")

    def click_element(self, locator):
        try:
            element = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))
            element.click()
            take_screenshot(self.driver, "click_element")
        except (TimeoutException, NoSuchElementException):
            print(f"Elemento no encontrado o no clickeable: {locator}")
