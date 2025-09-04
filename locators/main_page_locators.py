from selenium.webdriver.common.by import By


class MainPageLocators:

    #заголовок вопросы о важном
    TITLE_IMPORTANT_QUESTIONS = (By.XPATH,'//div[text() = "Вопросы о важном"]')
    #верхняя кнопка "Заказать"
    MAIN_ORDER_BUTTON = (By.CLASS_NAME, 'Button_Button__ra12g')
    #кнопка "Заказать" на середине страницы
    MIDDLE_ORDER_BUTTON = (By.XPATH, '//div[@class = "Home_FinishButton__1_cWm"]/button[text()="Заказать"]')
    
    #метод получения локатора вопроса
    @staticmethod
    def get_loc_question(question):
        return (By.XPATH,f'//div[text() = "{question}"]')
    
    #метод текста ответа
    @staticmethod
    def get_loc_answer(id):
        return (By.XPATH,f'//div[@id="{id}"]/p')
    #лого Яндекса на главной странице
    YANDEX_LOGO = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI')

    
 


