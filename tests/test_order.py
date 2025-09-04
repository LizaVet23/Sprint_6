import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from helper import *


class TestOrder:
    @allure.title('Проверка успешного создания заказа самоката')
    @pytest.mark.parametrize('button, button_name, name, last_name, address,metro_station, phone_number, date, rental_period, color, comment',
                            [
                                ('top button', 'наверху', *Generator().order()),
                                ('middle button', 'в середине', *Generator().order())
                            ])
    
    def test_order_with_different_entry_points(self, driver, button, button_name, name, last_name, address,metro_station, phone_number, date, rental_period, color, comment):
        allure.dynamic.description(f'Проверка создания заказа через кнопку {button_name} главной страницы')
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.open_main_page()
        main_page.click_order_button(button)
        order_page.enter_personal_information_for_order(name, last_name, address,metro_station, phone_number)
        order_page.enter_information_about_order(date, rental_period, color, comment)
        order_page.order_confirmation()
        is_displayed = order_page.order_has_placed()

        assert is_displayed == True

