import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from pytest import mark

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

# Тест №1: проверка заголовка страницы логина
def test_login_page_title(browser):
    browser.get("https://www.saucedemo.com")
    assert "Swag Labs" in browser.title

@pytest.mark.parametrize("username, password, should_pass", [
    ("standard_user", "secret_sauce", True),
    ("standard_user", "wrong_password", False),
    ("locked_out_user", "secret_sauce", False),
])

# Тест №2: проверка входа
def test_login(browser, username, password, should_pass):
    browser.get("https://www.saucedemo.com")
    
    browser.find_element(By.ID, "user-name").send_keys(username)
    browser.find_element(By.ID, "password").send_keys(password)
    browser.find_element(By.ID, "login-button").click()
    time.sleep(2)
    
    if should_pass:
        assert "inventory" in browser.current_url
    else:
        assert "error-message-container" in browser.page_source