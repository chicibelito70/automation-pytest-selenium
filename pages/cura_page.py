from selenium.webdriver.common.by import By

class CuraPage:
    MAKE_APPOINTMENT_BUTTON = (By.ID, "btn-make-appointment")

    def __init__(self, driver):
        self.driver = driver

    def click_make_appointment(self):
        self.driver.find_element(*self.MAKE_APPOINTMENT_BUTTON).click()