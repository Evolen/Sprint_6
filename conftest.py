import pytest
import requests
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
    driver.find_element(*LocatorsCookie.COOKIE).click()     
    return True     

     
             
    
