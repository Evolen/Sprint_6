import time
from selenium import webdriver
from selenium.webdriver.firefox.service import Service

driver = webdriver.Firefox()
driver.get("https://qa-scooter.praktikum-services.ru/")

time.sleep(100)
driver.quit()