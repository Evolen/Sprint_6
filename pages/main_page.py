import allure
from pages.base_page import BasePage
from locators.locators_questions import LocatorsQuestions

class MainPage(BasePage):
   
    @allure.step("Ответы на вопросы")
    def get_answer(self,questionLocator, answerLocator ):
        self.click_on_element(questionLocator)
        self.wait_for_element(answerLocator)
        return self.get_text_on_element(answerLocator) 

    