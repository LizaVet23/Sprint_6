import random
#import string
from faker import Faker
from datetime import datetime, timedelta

min_number = 9000000000
max_number = 9999999999
comments_list = [
            'Позвонить за 30 минут','Написать в WhatsApp',
            'Не звонить, сообщение в Telegram','Предупредить за час',
            'Связаться по указанному номеру','Оставить записку',
            'Предупредить о прибытии','Захватите цветы',
            'Пришел, увидел, передал!','Не звоните, просто бросьте заказ у двери и бегите, пока вас не заметили',
            'Пароль: Авадакедавра','Режим Ждуна активирован'
        ]
metro_station_list = [
        'Бульвар Рокоссовского','Преображенская площадь','Сокольники','Войковская',
        'Комсомольская','Красные Ворота','Чистые пруды','Лубянка',
        'Охотный Ряд','Библиотека имени Ленина','Кропоткинская','Парк культуры',
        'Фрунзенская','Воробьёвы горы','Университет','Юго-Западная',
        'Тропарёво','Саларьево'
    ]
min_days=0
max_days=5
date_format="%d.%m.%Y"

period_list = ['сутки', 'двое суток','трое суток','четверо суток',
            'пятеро суток','шестеро суток','семеро суток']

color_list = [ 'чёрный жемчуг', 'серая безысходность']


class Generators:
    def __init__(self):
        self.faker = Faker('ru_RU')
        self.min_number = min_number
        self.max_number = max_number
        self.comments = comments_list
        self.metro_station = metro_station_list
        self.min_days = min_days
        self.max_days = max_days
        self.date_format = date_format
        self.period = period_list
        
        self.color = color_list
        
    #генерация имени
    def name_generation(self):  
        return self.faker.first_name()
    
    #генерация фамилии
    def last_name_generation(self):  
        return self.faker.last_name()

    #генерация адреса
    def address_generation(self):
        street = self.faker.street_name()
        house = self.faker.random_int(min=1, max=1000)
        apartment = self.faker.random_int(min=1, max=1000)
        return f'Москва, {street}, дом {house}, кв. {apartment}'
    
    #генерация номера начинаюегося с +7
    def generate_number(self):
        number = random.randint(self.min_number, self.max_number)
        return f'+7{number}'
    
    #выбор случайного комментария
    def generate_comment(self):
        return random.choice(self.comments)
    
    #выбор случаной станции метро
    def metro_station_generator(self):
        return random.choice(self.metro_station)
    
    #генерация даты доставки
    def generate_date(self):
        today = datetime.now()
        days_to_add = random.randint(self.min_days, self.max_days)
        future_date = today + timedelta(days=days_to_add)
        return future_date.strftime(self.date_format)
    
    #выбор случайного периода аренды из списка
    def rental_period_generator(self):
        return random.choice(self.period)
    
    #выбор цвета
    def color_generator(self):
        return random.choice(self.color)
    
#генерация спичка аргументов для тестирования оформления заказа
class Generator:
    def __init__(self):
        self.generators = Generators()
    
    def order(self):
        return (
            self.generators.name_generation(),
            self.generators.last_name_generation(),
            self.generators.address_generation(),
            self.generators.metro_station_generator(),
            self.generators.generate_number(),
            self.generators.generate_date(),
            self.generators.rental_period_generator(),
            self.generators.color_generator(),
            self.generators.generate_comment())
    
