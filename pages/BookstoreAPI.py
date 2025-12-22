import allure
import requests

class Bookstore:

    def __init__(self, _base_url, token):
        self.base_url = _base_url
        self.auth = {
            "Authorization" : token
        }
    
    @allure.step("Отправка GET запроса на поиск книги по названию")  
    def get_search_book(self, text: str) -> requests.Response:
        result = requests.get(self.base_url+f"/v2/search/product?phrase={text}", headers=self.auth)
        return result

    @allure.step("Получение статус кода")
    def get_search_status_code(self, search: requests.Response) -> int:
        result = search.status_code
        return result

    @allure.step("Отправка запроса на поиск книги с методом PUT") 
    def put_search_book(self, text: str) -> requests.Response:
        result = requests.put(self.base_url+f"/v2/search/product?phrase={text}", headers=self.auth)
        return result
    