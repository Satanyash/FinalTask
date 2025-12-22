import allure
import pytest

from pages.BookstoreAPI import Bookstore

@allure.suite("Позитивные тесты API Читай-города")
@allure.epic("Читай-город")
@allure.title("Поиск книги на кириллице")
@allure.description("Проверка поиска по названию на кириллице")
@allure.feature("API поиск")
@allure.severity("CRITICAL")
@pytest.mark.api
def test_1_get_positive(bookstore: Bookstore, test_data: dict):
    """
        Функция с помощью токена авторизации отправляет GET запрос для
        поиска книги по тексту, проверяя валидацию кириллицы
    """
    name_book = test_data.get_cyrilic_name()
    search = bookstore.get_search_book(name_book)
    status = bookstore.get_search_status_code(search)
    with allure.step(f"Проверка соответствия статус кода {status} значению 200"):
        assert status == 200

@allure.suite("Позитивные тесты API Читай-города")
@allure.title("Поиск книги на латинице")
@allure.description("Проверка валидации текста поискового запроса с использованием латиницы")
@allure.feature("API поиск")
@allure.severity("CRITICAL")
@pytest.mark.api
def test_2_get_positive(bookstore: Bookstore, test_data: dict):
    """
        Функция с помощью токена авторизации отправляет GET запрос для
        поиска книги по тексту, проверяя валидацию латиницы
    """
    name_book = test_data.get_latin_name()
    search = bookstore.get_search_book(name_book)
    status = bookstore.get_search_status_code(search)
    with allure.step(f"Проверка соответствия статус кода {status} значению 200"):
        assert status == 200

@allure.suite("Позитивные тесты API Читай-города")
@allure.title("Поиска книги с цифрамии")
@allure.description("Проверка валидации текста поискового запроса с использованием цифр")
@allure.feature("API поиск")
@allure.severity("CRITICAL")
@pytest.mark.api
def test_3_get_positive(bookstore: Bookstore, test_data: dict):
    """
        Функция с помощью токена авторизации отправляет GET запрос для
        поиска книги по тексту, проверяя валидацию цифр в названии
    """
    name_book = test_data.get_number_name()
    search = bookstore.get_search_book(name_book)
    status = bookstore.get_search_status_code(search)

@allure.suite("Негативные тесты API Читай-города")
@allure.title("Поиск книги без токена авторизации")
@allure.description("Проверка результата обработки запроса без токена авторизации")
@allure.feature("API поиск")
@allure.severity("CRITICAL")
@pytest.mark.api
def test_4_get_negative(bookstore_no_auth: Bookstore):
    """
        Функция отправляет поисковый запрос без токена авторизации
    """
    search = bookstore_no_auth.get_search_book("Обломов") # в негативном тесте название не имеет значения
    status = bookstore_no_auth.get_search_status_code(search)
    with allure.step(f"Проверка соответствия статус кода {status} значению 401"):
        assert status == 401

@allure.suite("Негативные тесты API Читай-города")
@allure.title("Поиск книги с неподходящим видом запроса")
@allure.description("Проверка валидации запроса на предмет неправильного вида зпроса, например PUT")
@allure.feature("API поиск")
@allure.severity("CRITICAL")
@pytest.mark.api
def test_5_put_negative(bookstore: Bookstore):
    """
        Функция с помощью токена авторизации отправляет PUT запрос для
        поиска книги по тексту, проверяя валидацию по виду запросов, 
        отличных от GET
    """
    search = bookstore.put_search_book("Мастер и Маргарита") # в негативном тесте название не имеет значения
    status = bookstore.get_search_status_code(search)
    with allure.step(f"Проверка соответствия статус кода {status} значению 405"):
        assert status == 405