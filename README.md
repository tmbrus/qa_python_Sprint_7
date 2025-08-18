Тестирование API Яндекс.Самокат
Проект автоматизированного тестирования API сервиса Яндекс.Самокат.
📌 Содержание
•	Технологии
•	Структура проекта
•	Установка и запуск
•	Тестовое покрытие
•	Генерация отчёта
•	Фикстуры
•	Дополнительные возможности
🛠 Технологии
•	Python 3.9+
•	Pytest (фреймворк для тестирования)
•	Requests (HTTP-запросы)
•	Allure-pytest (генерация отчётов)
•	Pytest-rerunfailures (повторное выполнение упавших тестов)
📂 Структура проекта
text
Copy
Download
sprint_7_project/
├── .gitignore
├── pytest.ini
├── requirements.txt
├── README.md
│
├── api/                  # API-клиенты для работы с сервером
│   ├── __init__.py
│   ├── courier_api.py    # Методы для работы с курьерами
│   └── order_api.py      # Методы для работы с заказами
│
├── data/
│   ├── __init__.py
│   ├── urls.py           # URL эндпоинтов API
│   ├── courier_data.py   # Генераторы данных курьера
│   └── order_data.py     # Генераторы данных заказа
│
├── tests/
│   ├── __init__.py
│   ├── test_create_courier.py      # Тесты создания курьера
│   ├── test_login_courier.py       # Тесты авторизации
│   ├── test_create_order.py        # Тесты создания заказа
│   └── test_get_list_of_orders.py  # Тесты списка заказов
│
└── conftest.py           # Фикстуры Pytest
⚙️ Установка и запуск
1.	Клонировать репозиторий
bash
Copy
Download
git clone https://github.com/tmbrus/qa_python_Sprint_7
cd sprint_7_project
2.	Установить зависимости
bash
Copy
Download
pip install -r requirements.txt
3.	Запустить тесты
bash
Copy
Download
pytest
🧪 Тестовое покрытие
Основные тестируемые эндпоинты:
•	POST /api/v1/courier - создание курьера
o	Успешное создание
o	Ошибка при дублировании
o	Отсутствие обязательных полей
•	POST /api/v1/courier/login - авторизация курьера
o	Успешный логин
o	Неверные данные
o	Отсутствие полей
•	POST /api/v1/orders - создание заказа
o	С разными вариантами цветов (BLACK, GREY, оба, без цвета)
o	Проверка наличия track-номера
•	GET /api/v1/orders - список заказов
o	Проверка структуры ответа
o	Работа с параметром limit
📊 Генерация отчёта
1.	Запустить тесты с генерацией Allure-отчёта
bash
Copy
Download
pytest --alluredir=allure-results
2.	Просмотреть отчёт
bash
Copy
Download
allure serve allure-results
3.	Добавить отчёт в репозиторий
bash
Copy
Download
git add -f allure-results/
git commit -m "add allure report"
git push
🔧 Фикстуры
Проект использует Pytest-фикстуры для:
•	registered_courier - создаёт и удаляет тестового курьера
•	registered_courier_with_id - возвращает ID курьера для тестов