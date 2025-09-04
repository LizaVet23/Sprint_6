import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from url import main_site


class MainPage(BasePage):

    @allure.step('Открыть главную страницу')
    def open_main_page(self):
        self.open_page(main_site)
        self.wait_element(locator= MainPageLocators.YANDEX_LOGO)

    @allure.step('Скролл до вопроса')
    def scroll_to_questions(self,question):
        self.scroll_to_element(locator = MainPageLocators.get_loc_question(question))

    @allure.step('Нажать на вопрос и получить текст ответа')
    def click_on_question(self, question):
        self.click_on_element(locator = MainPageLocators.get_loc_question(question))
        self.wait_element(locator=MainPageLocators.get_loc_question(question))
        attribute = self.get_attribute_from_question(locator=MainPageLocators.get_loc_question(question), attribute='aria-controls')
        text_answer = self.get_text_on_element(locator = MainPageLocators.get_loc_answer(attribute))
        return text_answer
    
    @allure.step('Клик на кнопку "Заказать"')
    def click_order_button(self, button):
        if button == 'top button':
            self.click_on_element(locator = MainPageLocators.MAIN_ORDER_BUTTON)
        elif button == 'middle button':
            self.scroll_to_element(locator = MainPageLocators.MIDDLE_ORDER_BUTTON)
            self.click_on_element(locator = MainPageLocators.MIDDLE_ORDER_BUTTON)

        
    

    
    