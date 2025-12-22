import configparser

"""
    обращаемся к файловой системе и выгружаем содержимое 
    конфигурационного файла в оперативную память
"""
global_config = configparser.ConfigParser()
global_config.read('test_config.ini')

class ConfigProvider:

    def __init__(self):
        """
            Обращаемся к содержимому из 
            конфигурационного файла
        """
        self.config = global_config
    
    def get_ui_base_url(self) -> str:
        """
            Функция возвращает url главной 
            страницы интернет-магазина
            Читай-Город
        """
        return self.config["ui"].get("base_url")
    
    def get_ui_timeout(self) -> int:
        """
            Функция возвращает значение
            задержки в формате int
        """
        return self.config["ui"].getint("timeout")
    
    def get_browser_name(self) -> str:
        """
            Функция возвращает имя
            браузера
        """
        return self.config["ui"].get("browser")
    
    def get_api_base_url(self) -> str:
        """
            Функция возвращает url для
            API запросов
        """
        return self.config["api"].get("base_url")