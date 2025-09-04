from selenium.webdriver.common.by import By


class OrderPageLocators:

    #заголовок "Для кого самокат"
    HEADER_ORDER_PAGE = (By.CLASS_NAME,'Order_Header__BZXOb')
    #поле ввода имени
    NAME_FIELD = (By.XPATH, '//input[@placeholder="* Имя"]')
    #поле ввода фамилии
    LAST_NAME_FIELD = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    #поле ввода адреса доставки
    ADDRESS_FIELD = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    #поле ввода станции метро
    METRO_STATION_FIELD = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    #поле ввода номера телефона
    PHONE_NUMBER_FIELD = (By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]')
    #енопка "Далее" в первой части заполнения данных по заказу
    NEXT_BUTTON = (By.XPATH, '//button[text() = "Далее"]')
    #заголовок "Про аренду"
    HEADER_SECOND_ORDER_PART= (By.XPATH, '//div[text() = "Про аренду"]')
    #поле ввода даты доставки самоката
    DELIVERY_DATE_FIELD = (By.XPATH, '//input[@placeholder="* Когда привезти самокат"]')
    #дата в календаре введенная ранее
    SELECTED_DATE_IN_CALENDAR = (By.XPATH,'//div[contains(@class, "react-datepicker__day--selected")]')
    #поле с выпадающим списком срока аренды
    RENTAL_PERIOD_FIELD = (By.XPATH, '//div[text()="* Срок аренды"]')
    #поле ввода комментария для курьера
    COMMENT_FOR_COURIER_FIELD = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')
    #кнопка заказать в форме заказа самоката
    ORDER_BUTTON = (By.XPATH,'//div[@class = "Order_Buttons__1xGrp"]/button[text() = "Заказать"]')
    #заголовок подтверждения заказа "Хотите оформить заказ?"
    QUESTION_ORDER_CONFIRMATION_HEADER = (By.XPATH,'//div[text() = "Хотите оформить заказ?"]')
    #кнопка "Да" в форме подтверждения заказа
    ORDER_CONFIRMATION_BUTTON = (By.XPATH,'//button[text()="Да"]')
    #заголовок формы сообщающий об успешном оформлении заказа
    ORDER_IS_CONFIRMED_HEADER = (By.XPATH,'//div[text() = "Заказ оформлен"]')
    
    #станция метро из списка
    @staticmethod
    def choose_metro_station(name_station):
        return (By.XPATH,f'//div[text() = "{name_station}"]')
    
    #период аренды из списка
    @staticmethod
    def choose_rental_period(period):
        return (By.XPATH,f'//div[text() = "{period}"]') 
    
    #цвет в поле с чекбоксом
    @staticmethod
    def checkbox_color(color):
        return (By.XPATH, f'//label[text() = "{color}"]')
    
    #заголовок "Яндекса"
    YANDEX_LOGO = (By.CLASS_NAME, 'Header_LogoYandex__3TSOI')
    #заголовок "Самокат"
    SAMOKAT_LOGO = (By.CLASS_NAME,'Header_LogoScooter__3lsAR')
    


    
