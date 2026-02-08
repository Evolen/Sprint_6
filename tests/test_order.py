import allure
from selenium.webdriver.firefox.service import Service
from pages.order_page import OrderPage
from locators.locators_order import LocatorsOrder
from data import OrderTestOne
from data import OrderTestTwo

class TestOrder:

    @allure.title("Тест успешного заказа через кнопку Заказать в Header")    
    def test_click_order_header_button(self, driver, cookie):
        
        order_page = OrderPage(driver)
        order_page.click_order_header_button()
        order_page.fill_order_form(OrderTestOne.name, OrderTestOne.surname, OrderTestOne.address, OrderTestOne.phone_number)
        order_page.choice_metro_sokolniki()
        order_page.click_button_next()
        order_page.fill_order_date_second_february()
        order_page.choice_rental_period_one_day()
        order_page.choice_checkbox_black()
        order_page.fill_comment(OrderTestOne.comment)
        order_page.click_button_finish()
        order_page.click_order_confirmation()        
        order = order_page.check_order_complete()
        assert order == "Посмотреть статус"
      
    @allure.title("Тест успешного заказа через кнопку Заказать в середине страницы")     
    def test_order_button(self, driver, cookie):
        order_page = OrderPage(driver)
        order_page.click_order_button()
        order_page.fill_order_form(OrderTestTwo.name_two, OrderTestTwo.surname_two, OrderTestTwo.address_two, OrderTestTwo.phone_number_two)
        order_page.choice_metro_sokol()
        order_page.click_button_next()
        order_page.fill_order_date_third_february()
        order_page.choice_rental_period_three_day()
        order_page.choice_checkbox_grey()
        order_page.fill_comment(OrderTestTwo.comment_two)
        order_page.click_button_finish()
        order_page.click_order_confirmation()        
        order = order_page.check_order_complete()
        assert order == "Посмотреть статус"

class TestLogo:
    
    @allure.title("Тест перехода на основную страницу при нажатиии на логотип Самокат")    
    def test_click_logo_scooter(self, driver, cookie):
        order_page = OrderPage(driver)
        order_page.click_order_header_button()
        main_page = order_page.check_click_logo_scooter()        
        assert main_page == 'УЧЕБНЫЙ ТРЕНАЖЕР'

    @allure.title("Тест перехода на страницу Дзен при нажатиии на логотип Яндекс")     
    def test_click_logo_yandex(self, driver, cookie):
        order_page = OrderPage(driver)
        dzen_page = 'https://dzen.ru/?yredirect=true'
        order_page.click_logo_yandex(dzen_page)
        current_page = order_page.url
        assert current_page == dzen_page