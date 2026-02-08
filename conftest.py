import pytest
import requests
from pages.base_page import BasePage
from selenium import webdriver

from selenium.webdriver.firefox.service import Service
from locators.locator_cookie import LocatorsCookie
from curl import *



@pytest.fixture(scope="function")
def driver():  
      
    browser = webdriver.Firefox()      
    browser.get('https://qa-scooter.praktikum-services.ru/')    
    yield browser
    browser.quit()
    

@pytest.fixture()
def cookie(driver):
    base_page = BasePage(driver)
    base_page.click_on_element(LocatorsCookie.COOKIE)

     
             
    
