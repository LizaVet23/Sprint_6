import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators
from url import order_site, dzen_site_redirect
from helper import *


class OrderPage(BasePage):

    @allure.step('Заполнить первую страницу заказа "Для кого самокат"')
    def enter_personal_information_for_order(self, name, last_name, address,metro_station, phone_number):

        self.send_keys_to_field(locator=OrderPageLocators.NAME_FIELD, keys=name)
        self.send_keys_to_field(locator=OrderPageLocators.LAST_NAME_FIELD, keys=last_name)
        self.send_keys_to_field(locator=OrderPageLocators.ADDRESS_FIELD, keys=address)
        metro_station = metro_station
        self.send_keys_to_field(locator=OrderPageLocators.METRO_STATION_FIELD, keys=metro_station)
        self.click_on_element(locator=OrderPageLocators.choose_metro_station(metro_station))
        self.send_keys_to_field(locator=OrderPageLocators.PHONE_NUMBER_FIELD, keys=phone_number)
        self.click_on_element(locator=OrderPageLocators.NEXT_BUTTON)
        self.wait_element(locator=OrderPageLocators.HEADER_SECOND_ORDER_PART)

    
    @allure.step('Заполнить вторую страницу заказа "Об аренде"')
    def enter_information_about_order(self, date, rental_period, color, comment):#
        self.send_keys_to_field(locator=OrderPageLocators.DELIVERY_DATE_FIELD, keys=date)
        self.click_on_element(locator=OrderPageLocators.SELECTED_DATE_IN_CALENDAR)
        self.click_on_element(locator=OrderPageLocators.RENTAL_PERIOD_FIELD)
        self.click_on_element(locator=OrderPageLocators.choose_rental_period(rental_period))
        self.click_on_element(locator=OrderPageLocators.checkbox_color(color))
        self.send_keys_to_field(locator=OrderPageLocators.COMMENT_FOR_COURIER_FIELD, keys=comment)
        self.click_on_element(locator=OrderPageLocators.ORDER_BUTTON)
        self.wait_element(locator=OrderPageLocators.QUESTION_ORDER_CONFIRMATION_HEADER)

    @allure.step('Подтвердить заказ')
    def order_confirmation(self):
        self.click_on_element(locator=OrderPageLocators.ORDER_CONFIRMATION_BUTTON)
        self.wait_element(locator=OrderPageLocators.ORDER_IS_CONFIRMED_HEADER)

    @allure.step('Подтвердить видимость подписи "Заказ оформлен"')
    def order_has_placed(self):
        return self.check_element_displayed(locator=OrderPageLocators.ORDER_IS_CONFIRMED_HEADER)

    @allure.step('Открыть страницу заказа самоката')
    def open_order_page(self):
        self.open_page(order_site)
        self.wait_element(locator=OrderPageLocators.HEADER_ORDER_PAGE)

    @allure.step('Клик на логотип "Яндекса" и ожидание открытия новой вкладки')
    def click_on_yandex_logo(self):
        self.click_on_element(locator=OrderPageLocators.YANDEX_LOGO)
        #self.wait_new_browser_tab()
        self.switch_to_window(1)
        self.wait_url(url=dzen_site_redirect)

    @allure.step('Клик на логотип "Самокат"')
    def click_on_samokat_logo(self):
        self.click_on_element(locator=OrderPageLocators.SAMOKAT_LOGO)

    @allure.step('Получить url страницы')
    def get_url(self):
        return self.get_url_on_page()

