from selenium.webdriver.common.by import By
from screenshots import take_screenshot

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
        element = self.driver.find_element(*locator)
        element.clear()
        element.send_keys(text)
        take_screenshot(self.driver, "enter_text")

    def click_element(self, locator):
        element = self.driver.find_element(*locator)
        element.click()
        take_screenshot(self.driver, "click_element")
