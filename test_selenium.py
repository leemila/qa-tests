from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Открываем браузер
driver = webdriver.Chrome()

# Переходим на Google
driver.get("https://www.google.com")
time.sleep(2)

# Находим поисковую строку
search_box = driver.find_element(By.NAME, "q")

# Вводим текст
search_box.send_keys("Python Selenium тестирование")

# Нажимаем Enter
search_box.send_keys(Keys.ENTER)

# Ждём, чтобы увидеть результаты
time.sleep(3)

# Закрываем браузер
driver.quit()