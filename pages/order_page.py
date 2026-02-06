import allure
from pages.base_page import BasePage
from locators.locators_order import LocatorsOrder

class OrderPage(BasePage):
   
    @allure.step("Нажать на кнопку Заказать в верху страницы")
    def click_order_header_button(self):
        self.click_on_element(LocatorsOrder.ORDER_BUTTON_HEADER)

    @allure.step("Нажать на кнопку Заказать в середине страницы")
    def click_order_button(self):
        self.scroll_to_element(LocatorsOrder.ORDER_BUTTON)  
        self.click_on_element(LocatorsOrder.ORDER_BUTTON)   

    @allure.step("Заполнение текстовых полей в форме заказа")   
    def fill_order_form(self, name, surname, address, phone_number):
        
        self.send_keys_to_input(LocatorsOrder.NAME, name)
        self.send_keys_to_input(LocatorsOrder.SURNAME, surname)
        self.send_keys_to_input(LocatorsOrder.ADDRESS, address)
        self.send_keys_to_input(LocatorsOrder.PHONE_NUMBER, phone_number)

    @allure.step("Выбор даты Когда привезти самокат - 2е февраля")
    def fill_order_date_second_february(self):
        self.click_on_element(LocatorsOrder.DATE)
        self.click_on_element(LocatorsOrder.DATE_ELEMENT_ONE)
   
    @allure.step("Выбор даты Когда привезти самокат - 3е февраля")
    def fill_order_date_third_february(self):
        self.click_on_element(LocatorsOrder.DATE)
        self.click_on_element(LocatorsOrder.DATE_ELEMENT_TWO)

    @allure.step("Выбор черного цвета")
    def choice_checkbox_black(self):
        self.click_on_element(LocatorsOrder.COLOR_BLACK)  

    @allure.step("Выбор серого цвета")
    def choice_checkbox_grey(self):
        self.click_on_element(LocatorsOrder.COLOR_GREY) 

    @allure.step("Выбор срока аренды - 1 сутки")
    def choice_rental_period_one_day(self):
        self.click_on_element(LocatorsOrder.RENTAL_PERIOD) 
        self.click_on_element(LocatorsOrder.RENTAL_PERIOD_ONE_DAY) 

    @allure.step("Выбор срока аренды - 3 суток")
    def choice_rental_period_three_day(self):
        self.click_on_element(LocatorsOrder.RENTAL_PERIOD) 
        self.click_on_element(LocatorsOrder.RENTAL_PERIOD_THREE_DAY)

    @allure.step("Указать комментария")
    def fill_comment(self, comment):
        self.send_keys_to_input(LocatorsOrder.COMMENT, comment)

    @allure.step("Нажать на кнопку Далее")
    def click_button_next(self):
        self.click_on_element(LocatorsOrder.NEXT_BUTTON) 

    @allure.step("Нажать на кнопку Заказать в форме заказа")
    def click_button_finish(self):
        self.click_on_element(LocatorsOrder.FINISH_ORDER_BUTTON) 

    @allure.step("Нажать на кнопку подтверждения заказа")
    def click_order_confirmation(self):
        self.click_on_element(LocatorsOrder.ORDER_CONFIRMATION) 

    @allure.step("Поиск кнопки Проверить статус")
    def check_order_complete(self):
        return self.get_text_on_element(LocatorsOrder.CHECK_STATUS)

    @allure.step("Нажать на Самокат в лого")
    def check_click_logo_scooter(self):
        self.click_on_element(LocatorsOrder.LOGO_SCOOTER)
        return self.get_text_on_element(LocatorsOrder.LOGO)
        
    @allure.step("Нажать на Яндекс в лого")
    def click_logo_yandex(self, page):        
        self.click_on_element(LocatorsOrder.LOGO_YANDEX)   
        self.driver.switch_to.window(self.driver.window_handles[1])
        self.check_dzen(page)      

    @allure.step("Выбор метро Сокольники в форме заказа")
    def choice_metro_sokolniki(self):
        self.click_on_element(LocatorsOrder.METRO)
        self.click_on_element(LocatorsOrder.METRO_SOKOLNIKI)

    @allure.step("Выбор метро Сокол в форме заказа")
    def choice_metro_sokol(self):
        self.click_on_element(LocatorsOrder.METRO)
        self.click_on_element(LocatorsOrder.METRO_SOKOL)    

    
