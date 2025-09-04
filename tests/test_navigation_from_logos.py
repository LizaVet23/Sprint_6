import allure
import pytest
from pages.order_page import OrderPage
from url import *


class TestNavigationFromLogos:
    @allure.title('Проверка перехода со страницы заказа самоката на сервис "Дзен"')
    @allure.description('Проверка открытия вкладки со страницей "Дзена" при клике на логотип "Яндекс"')
    def test_navigation_with_click_on_yandex_logo(self, driver):
        order_page = OrderPage(driver)
        order_page.open_order_page()
        order_page.click_on_yandex_logo()
        assert order_page.get_url() == dzen_site_redirect

    @allure.title('Проверка перехода со страницы заказа самоката на галвную страницу заказа самоката')
    @allure.description('Проверка перехода со страницы заказа самоката при клике на логотип "Самокат" на главную страницу сервиса')
    def test_navigation_with_click_on_samokat_logo(self, driver):
        order_page = OrderPage(driver)
        order_page.open_order_page()
        order_page.click_on_samokat_logo()
        assert order_page.get_url() == main_site  

