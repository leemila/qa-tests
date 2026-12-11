import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from pytest import mark
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages import LoginPage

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
    page = LoginPage(browser)
    page.open()
    page.enter_username(username)
    page.enter_password(password)
    page.click_login()

    if should_pass:
        WebDriverWait(browser, 10).until(
            EC.url_contains("inventory")
        )
        assert "inventory" in browser.current_url
    else:
        error_text = page.get_error_message() 
        assert "Epic sadface" in error_text