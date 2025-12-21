import json

"""
    обращаемся к файловой системе и выгружаем содержимое 
    json файла в оперативную память
"""
my_file = open('test_data.json')
global_data = json.load(my_file)

class DataProvider:

    def __init__(self):
        """
            Обращаемся к содержимому из 
            конфигурационного файла
        """
        self.data = global_data
    
    def get_normal_number(self) -> str:
        """
            Функция возвращает значение
            обычного номера телефона
        """
        return self.data.get("normal_number")
    
    def get_number_with_letters(self) -> str:
        """
            Функция возвращает значение
            номера телефона с буквами
        """
        return self.data.get("number_with_letters")
    
    def get_cyrilic_name(self) -> str:
        """
            Функция возвращает url для
            API запросов
        """
        return self.data.get("cyrilic_name")
    
    def get_latin_name(self) -> str:
        """
            Функция возвращает url для
            API запросов
        """
        return self.data.get("latin_name")
    
    def get_number_name(self) -> str:
        """
            Функция возвращает url для
            API запросов
        """
        return self.data.get("number_name")
    
    def get_token(self) -> str:
        """
            Функция возвращает url главной 
            страницы интернет-магазина
            Читай-Город
        """
        return self.data.get("token")