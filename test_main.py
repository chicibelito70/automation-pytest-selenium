import time
import pytest
from selenium import webdriver
from screenshot_utils import save_screenshot, clear_screenshots

class TestExample:

    @classmethod
    def setup_class(cls):
        clear_screenshots()

    def test_webdriver_example(self):
        driver = webdriver.Chrome()
        driver.get("https://www.youtube.com")
        time.sleep(10)
        save_screenshot(driver, "youtube.png", "test_webdriver_example")
        driver.quit()

    def test_webdriver_example2(self):
        driver = webdriver.Chrome()
        driver.get("https://www.google.com")
        time.sleep(10)
        save_screenshot(driver, "google.png", "test_webdriver_example2")
        driver.quit()
