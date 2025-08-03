import time
import pytest
from flaky import flaky
from selenium import webdriver

from pages.login_page import LoginPage
from pages.cura_page import CuraPage

TEST_NAME = "abrir el navegador"

@flaky(max_runs=1, min_passes=1)
def test_login_and_appointment(save_screenshot_fixture, clear_screenshots_fixture, web_driver):
    clear_screenshots_fixture()
    driver = webdriver.Chrome()
    driver.get("https://katalon-demo-cura.herokuapp.com")

    
    time.sleep(2)

    driver.quit()
