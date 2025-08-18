import pytest
import allure
import random
import time
from data.urls import Urls
from data.courier_data import CourierData
from api.courier_api import CourierAPI

@pytest.fixture
def registered_courier():
    """Фикстура для регистрации тестового курьера с автоматическим удалением"""
    login = f"test_{CourierData.generate_random_string(8)}_{random.randint(1000, 9999)}"
    password = CourierData.generate_random_string(10)
    first_name = "ТестовыйКурьер"

    with allure.step("Регистрация тестового курьера"):
        response = CourierAPI.create_courier(login, password, first_name)

    yield (login, password, first_name)

    with allure.step("Удаление тестового курьера"):
        login_response = CourierAPI.login_courier(login, password)

        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id:
                CourierAPI.delete_courier(courier_id)

@pytest.fixture
def registered_courier_with_id(registered_courier):
    """Фикстура возвращает курьера с его ID"""
    login, password, _ = registered_courier

    with allure.step("Получение ID курьера"):
        for attempt in range(3):
            response = CourierAPI.login_courier(login, password)
            if response.status_code == 200:
                courier_id = response.json().get("id")
                if courier_id:
                    yield (login, password, courier_id)
                    return
            time.sleep(1)

        pytest.fail("Не удалось получить ID курьера после 3 попыток")





