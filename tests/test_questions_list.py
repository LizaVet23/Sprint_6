
import allure
import pytest
from pages.main_page import MainPage
from data import ConstListOfQuestions


class TestQuestionsList:
    @allure.title('Проверка списка вопросов и ответов "Вопросы о важном" на главной странице сайта заказа Самоката')
    @allure.description('Проверка соответствия вопроса и ответа')
    @pytest.mark.parametrize('question, answer', ConstListOfQuestions.LIST_OF_QUESTION)
    def test_question_list(self, driver, question, answer):

        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.scroll_to_questions(question)
        text_answer= main_page.click_on_question(question)
        assert text_answer == answer




        