import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Подождать видимость элемента')
    def wait_element(self, locator, timeout=15):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            
    @allure.step('Скролл до элемента')
    def scroll_to_element(self, locator, timeout=15):
        element = self.wait_element(locator, timeout)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step('Клик на элемент')
    def click_on_element(self, locator, timeout=15):
        element = self.wait_element(locator, timeout)
        element.click()
         

    @allure.step('Ввести текст в поле ввода')
    def send_keys_to_field(self, locator, keys, timeout=15):
        element = self.wait_element(locator, timeout)
        element.clear()
        element.send_keys(keys)

    @allure.step('Получить текст элемента')
    def get_text_on_element(self, locator,  timeout=15):
        element = self.wait_element(locator, timeout)
        return element.text
        
    @allure.step('Получить url страницы')
    def get_url_on_page(self):
        return self.driver.current_url
    
    @allure.step('Открыть страницу')
    def open_page(self, url):
        self.driver.get(url)
    
    @allure.step('Получить атрибут элемента')
    def get_attribute_from_question(self, locator, attribute):
        element = self.driver.find_element(*locator)
        return element.get_attribute(attribute)
    
    @allure.step('Проверка видимости элемента')
    def check_element_displayed(self, locator):
        element = self.driver.find_element(*locator)
        return element.is_displayed()

    @allure.step('Переход на новую вкладку')    
    def switch_to_window(self,number):
        self.driver.switch_to.window(self.driver.window_handles[number])

    @allure.step('Oжидание определенного Url') 
    def wait_url(self,url, timeout=15):      
        return WebDriverWait(self.driver, timeout).until(EC.url_to_be(url))

 
