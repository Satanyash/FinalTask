# FinalTask

##  Шаблон для автоматизации тестирования на python

### Шаги:
1. Склонировать проект 'git clone https://github.com/Satanyash/FinalTask.git'
2. Установить все зависимости
3. Добавить токен авторизации (инструкция представлена ниже)
4. Запустить тесты 'pytest'
5. Сформировать отчет 'allure generate allure-files -o allure-report'
6. Открыть отчет 'allure open allure-report'

### Добавление токена авторизации:
1. Перейти на 'https://www.chitai-gorod.ru/'
2. Авторизоваться по номеру телефона
3. Через средства разработчика перейти во вкладку Application
4. Перейти в Cookie и ввести в фильтр "access-token"
5. Нажать чекбокс "Show URL-decoded" и скопировать текст токена ниже
6. Поместить текст токена в параметр 'token' файла 'test_data.json'

### Стек:
- pytest
- selenium
- requests

### Структура:
- ./test - тесты
- ./pages - описание страниц
- ./api - хэлперы для работы с API
- test_config.ini - настройки для тестов
- test_data.json - тестовые данные

### Полезные ссылки:
- [Шпаргалка по markdown](https://gist.github.com/OlgaMurzina/a094b7bfa6f15b25c683309885d68dbb)
- [Генератор .gitignore](https://www.toptal.com/developers/gitignore/)

### Библиотеки
- pip install pytest
- pip install selenium
- pip install allure-pytest
- pip install requests