import pytest
from selenium import webdriver
from screenshot_utils import save_screenshot, clear_screenshots

@pytest.fixture
def web_driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def save_screenshot_fixture():
    return save_screenshot

@pytest.fixture
def clear_screenshots_fixture():
    return clear_screenshots