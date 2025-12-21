import pytest
import allure
from selenium import webdriver

from pages.MainPage import MainPage
from pages.BookstoreAPI import Bookstore
from configuration.ConfigProvider import ConfigProvider
from testdata.DataProvider import DataProvider
 
@pytest.fixture(scope="session")
def browser():
    """
        Фикстура запускает и настраивает браузер
         в зависимости от значения в конфигурационном
         файле, а также закрывает бразуер в конце
         выполнения тестов
    """
    with allure.step("Запуск и настройка браузера"):
        browser_name = ConfigProvider().get_browser_name()
        base_url = ConfigProvider().get_ui_base_url()
        timeout = ConfigProvider().get_ui_timeout()
        if browser_name == "chrome":
            browser = webdriver.Chrome()
        elif browser_name == "firefox":
            browser = webdriver.Firefox()
        browser.implicitly_wait(timeout)
        browser.maximize_window()
        main_page = MainPage(browser, base_url)
        yield main_page
    with allure.step("Закрытие браузера"):
        browser.quit()

@pytest.fixture(scope="session")
@allure.step("Вывод данных для авторизации") 
def bookstore():
    """
        Фикстура выгружает данные для авторизации
        в начале выполнения тестов
    """
    token = DataProvider().get_token()
    base_url = ConfigProvider().get_api_base_url()
    auth = Bookstore(base_url, token)
    return auth

@pytest.fixture
@allure.step("Вывод данных для авторизации с пустым токеном") 
def bookstore_no_auth():
    """
        Фикстура выгружает данные для авторизации
        в начале выполнения тестов, но с пустым токеном
    """
    token = ""
    base_url = ConfigProvider().get_api_base_url()
    auth = Bookstore(base_url, token)
    return auth

@pytest.fixture
@allure.step("Подготовка тестовых данных") 
def test_data():
    """
        Фикстура выгружает тестовые данные из
        файла и подготавливает их к выполнению
        тестов
    """
    return DataProvider()