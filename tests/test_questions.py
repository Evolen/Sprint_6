
import allure
from selenium.webdriver.firefox.service import Service
from pages.main_page import MainPage
from locators.locators_questions import LocatorsQuestions



class TestQuestions:

    @allure.title("Тест ответов на вопросы")
    @allure.description("Проверка получения ответа на вопросы")
    def test_cost_pay(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.COST_PAY, LocatorsQuestions.COST_PAY_ANSWER)
        assert answer == "Сутки — 400 рублей. Оплата курьеру — наличными или картой."     
             
              
    def test_several_scooters(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.SEVERAL_SCOOTERS, LocatorsQuestions.SEVERAL_SCOOTERS_ANSWER)
        assert answer == "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим." 

    def test_time_rent(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.TIME_RENT, LocatorsQuestions.TIME_RENT_ANSWER)
        assert answer == "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."      

    def test_rent_now(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.RENT_NOW, LocatorsQuestions.RENT_NOW_ANSWER)
        assert answer == "Только начиная с завтрашнего дня. Но скоро станем расторопнее."  

    def test_extend_or_return_earlier(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.EXTEND_OR_RETURN_EARLIER, LocatorsQuestions.EXTEND_OR_RETURN_EARLIER_ANSWER)
        assert answer == "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."  

    def test_charger(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.CHARGER, LocatorsQuestions.CHARGER_ANSWER)
        assert answer == "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится." 

    def test_cancel_order(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.CANCEL_ORDER, LocatorsQuestions. CANCEL_ORDER_ANSWER)
        assert answer == "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои." 

    def test_mkad(self, driver, cookie):
        main_page = MainPage(driver)
        answer = main_page.get_answer(LocatorsQuestions.MKAD, LocatorsQuestions. MKAD_ANSWER)
        assert answer == "Да, обязательно. Всем самокатов! И Москве, и Московской области." 