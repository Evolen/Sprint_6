import pytest
import allure
from selenium.webdriver.firefox.service import Service
from pages.main_page import MainPage
from locators.locators_questions import LocatorsQuestions



class TestQuestions:

    @allure.title("Тест ответов на вопросы")
    @allure.description("Проверка получения ответа на вопросы")
    @pytest.mark.parametrize("questionLocator, answerLocator, expected_result", [
        (LocatorsQuestions.COST_PAY, LocatorsQuestions.COST_PAY_ANSWER, "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
        (LocatorsQuestions.SEVERAL_SCOOTERS, LocatorsQuestions.SEVERAL_SCOOTERS_ANSWER, "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим." ),
        (LocatorsQuestions.TIME_RENT, LocatorsQuestions.TIME_RENT_ANSWER, "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30." ),
        (LocatorsQuestions.RENT_NOW, LocatorsQuestions.RENT_NOW_ANSWER,"Только начиная с завтрашнего дня. Но скоро станем расторопнее." ),
        (LocatorsQuestions.EXTEND_OR_RETURN_EARLIER, LocatorsQuestions.EXTEND_OR_RETURN_EARLIER_ANSWER, "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010." ),
        (LocatorsQuestions.CHARGER, LocatorsQuestions.CHARGER_ANSWER, "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."),
        (LocatorsQuestions.CANCEL_ORDER, LocatorsQuestions. CANCEL_ORDER_ANSWER, "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."),
        (LocatorsQuestions.MKAD, LocatorsQuestions. MKAD_ANSWER,"Да, обязательно. Всем самокатов! И Москве, и Московской области." )
    ])
    def test_question(self, driver, cookie, questionLocator, answerLocator, expected_result):
        main_page = MainPage(driver)
        answer = main_page.get_answer(questionLocator, answerLocator)
        assert answer == expected_result 
             
           

    

   