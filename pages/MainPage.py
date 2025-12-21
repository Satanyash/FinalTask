import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By

class MainPage:

    @allure.step("Открытие главной страницы интернет-магазина Читай-Город")
    def __init__(self, _driver: WebDriver, base_url):
        """
            Эта функция открывает главную страницу Читай-города и 
            ожидает ее загрузки при создании экземпляра класса
        """
        self.driver = _driver
        self.driver.get(base_url: str)
        WebDriverWait(self.driver, 30).until(
            EC.title_is(("«Читай-город» – интернет-магазин книг"))
        )


    @allure.step("Нажатие кнопки «Войти»")
    def go_to_auth(self):
        """
            Эта функция открывает окно авторизации по номеру
            телефона и ожидает появления окна
        """
        self.driver.find_element(By.XPATH, "//button[(@class='header-controls__btn') and (@aria-label='Меню профиля')]").click()
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".ui-modal__slot-wrapper"))
        )

    @allure.step("Очистка поля ввода номера телефона")
    def clear_phone_number(self):
        """
            Эта функция очищает поле ввода номера телефона
        """
        self.driver.find_element(By.CSS_SELECTOR, ".ui-input-phone__input").clear()
    
    @allure.step("Ввод номера телефона")
    def input_phone_number(self, number: str):
        """
            Эта функция вводит номер телефона в поле ввода
        """
        self.driver.find_element(By.CSS_SELECTOR, ".ui-input-phone__input").send_keys(number)

    @allure.step("Проверка отображения введенного номера")
    def check_phone_number(self, number: str) -> bool:
        """
            Эта функция принимает на вход строку
            с номером телефона, проверяет соответствие
            полученного номера тому, что в поле ввода
            и возвращает True или False
        """
        result = False
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element_attribute((By.CSS_SELECTOR, ".ui-input-phone__input"), "value", number)
        )
        current_number = self.driver.find_element(By.CSS_SELECTOR, ".ui-input-phone__input").get_attribute("value")
        if current_number == number:
            result = True
        return result
    
    @allure.step("Проверка доступности кнопки")
    def check_code_button_positive(self) -> bool:
        """
            Эта функция проверяет доступность нажатия
            кнопки "Получить код"
        """
        element = self.driver.find_element(By.CSS_SELECTOR, ".chg-app-button.auth-modal-content__button.auth-modal-content__button")
        try: 
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(element)
            )
            result = True
        except:
            result = False
        return result
    
    @allure.step("Проверка недоступности кнопки")
    def check_code_button_negative(self) -> bool:
        """
            Эта функция проверяет недоступность нажатия
            кнопки "Получить код"
        """
        element = self.driver.find_element(By.CSS_SELECTOR, ".chg-app-button.auth-modal-content__button.auth-modal-content__button")
        try: 
            WebDriverWait(self.driver, 0.1).until(
                EC.element_to_be_clickable(element)
            )
            result = True
        except:
            result = False
        return result
    
    @allure.step("Закрытие окна авторизации")   
    def close_auth_window(self):
        """
            Эта функция закрывает окно авторизации
        """
        self.driver.find_element(By.CSS_SELECTOR, ".chg-utility-button.ui-header-modal__close").click()

    @allure.step("Нажатие на поле поиска")   
    def click_search_field(self):
        """
            Эта функция нажимает на поле поиска
        """
        self.driver.find_element(By.CSS_SELECTOR, ".app-search__form").click()

    @allure.step("Нажатие на кнопку поиска")   
    def click_search_button(self):
        """
            Эта функция нажимает на кнопку поиска
        """
        self.driver.find_element(By.CSS_SELECTOR, ".search-form__icon-search").click()

    @allure.step("Очистка поля поиска")   
    def clear_search_field(self):
        """
            Эта функция очищает поле поиска
        """
        self.driver.find_element(By.CSS_SELECTOR, ".search-form__input--search").clear()

    @allure.step("Ввод текста в поле поиска")   
    def text_in_search_field(self, search: str):
        """
            Эта функция принимает на вход строку с
            поисковым запросом и вводит этот текст
            в поле поиска
        """
        self.driver.find_element(By.CSS_SELECTOR, ".search-form__input--search").send_keys(search)

    @allure.step("Проверка введенного в поле поиска текста")   
    def check_text_in_search_field(self, search: str) -> bool:
        """
            Эта функция принимает на вход строку с
            поисковым запросом и проверяет находится
            ли этот текст в поле поиска
        """
        result = False
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element_attribute((By.CSS_SELECTOR, ".search-form__input--search"), "value", search)
        )
        current_search = self.driver.find_element(By.CSS_SELECTOR, ".search-form__input--search").get_attribute("value")
        if current_search == search:
            result = True
        return result

    @allure.step("Проверка появления подсказок")   
    def check_search_hints(self) -> bool:
        """
            Эта функция проверяет отображение подсказок и
            возвращает True или False

        """
        try: 
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.XPATH, f"//span[@class='suggests-list__header' and text()='Популярные запросы']"))
            )
            result = True
        except:
            result = False
        return result