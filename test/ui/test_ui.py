import allure
import pytest

from pages.MainPage import MainPage

@allure.suite("Негативные тесты UI главной страницы Читай-города")
@allure.epic("Читай-город")
@allure.title("Пустой номер телефона")
@allure.description("Проверка ввода пустого номера телефона")
@allure.feature("Пустой номер телефона")
@allure.severity("CRITICAL")
@pytest.mark.ui
def test_negative_no_phone_number(browser: MainPage):
    """
        Эта функция тестирует доступность кнопки 'Получить код'
        при пустом поле ввода
    """
    main_page = browser
    main_page.go_to_auth()
    main_page.clear_phone_number()
    result_button = main_page.check_code_button_negative()
    main_page.close_auth_window()
    with allure.step("Проверка доступности кнопки 'Получить код'"):
        assert result_button == False

@allure.suite("Позитивные тесты UI главной страницы Читай-города")
@allure.title("Обычный номер телефона")
@allure.description("Проверка ввода обычного номера телефона")
@allure.feature("Обычный номер телефона")
@allure.severity("CRITICAL")
@pytest.mark.ui
def test_positive_basic_phone_number(browser: MainPage, test_data: dict):
    """
        Эта функция тестирует доступность кнопки 'Получить код' 
        при вводе обычного номера телефона
    """
    main_page = browser
    number = test_data.get_normal_number()
    main_page.go_to_auth()
    main_page.clear_phone_number()
    main_page.input_phone_number(number)
    result_number = main_page.check_phone_number(number)
    result_button = main_page.check_code_button_positive()
    main_page.close_auth_window()
    with allure.step("Проверка отображения введенного номера"):
        assert result_number == True
    with allure.step("Проверка доступности кнопки 'Получить код'"):
        assert result_button == True
    
@allure.suite("Негативные тесты UI главной страницы Читай-города")
@allure.title("Номер телефона с буквами")
@allure.description("Проверка ввода номера телефона с буквами")
@allure.feature("Номер телефона с буквами")
@allure.severity("CRITICAL")
@pytest.mark.ui
def test_negative_phone_number_with_letters(browser: MainPage, test_data: dict):
    """
        Эта функция тестирует доступность кнопки 'Получить код' 
        при вводе букв в поле ввода номера
    """
    main_page = browser
    number = test_data.get_number_with_letters()
    main_page.go_to_auth()
    main_page.clear_phone_number()  
    main_page.input_phone_number(number)
    result_number = main_page.check_phone_number(number)
    result_button = main_page.check_code_button_negative()
    main_page.close_auth_window()
    with allure.step("Проверка отображения введенного номера"):
        assert result_number == True
    with allure.step("Проверка доступности кнопки 'Получить код'"):
        assert result_button == False

@allure.suite("Позитивные тесты UI главной страницы Читай-города")
@allure.title("Подсказки поля поиска")
@allure.description("Проверка появления подсказок при нажатии на поле поиска")
@allure.feature("Подсказки поля поиска")
@allure.severity("CRITICAL")
@pytest.mark.ui
def test_postive_search_field_hints(browser: MainPage):
    """
        Эта функция тестирует появление подсказок при нажатии
        на поле поиска
    """
    main_page = browser
    main_page.click_search_field()
    result = main_page.check_search_hints()
    with allure.step("Проверка появления подсказок"):
        assert result == True

@allure.suite("Негативные тесты UI главной страницы Читай-города")
@allure.title("Поиск при пустом поле ввода")
@allure.description("Проверка открытия страницы результатами при пустом запросе поиска")
@allure.feature("Поиск при пустом поле ввода")
@allure.severity("CRITICAL")
@pytest.mark.ui
def test_negative_empty_search(browser: MainPage):
    """
        Эта функция тестирует открытие страницы с результатами
        при пустом поле поиска
    """
    main_page = browser
    main_page.click_search_field()
    main_page.clear_search_field()
    main_page.click_search_button()
    result = main_page.check_search_hints()
    with allure.step("Проверка появления подсказок"):  #Если появлись подсказки, значит страница с результатами не открылась
        assert result == True