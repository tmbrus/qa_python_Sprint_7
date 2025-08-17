
import pytest
import requests
import allure
import random
from data.urls import Urls
from data.courier_data import CourierData


@pytest.fixture
def registered_courier():
    # Генерируем уникальные данные для курьера
    login = f"test_{CourierData.generate_random_string(8)}_{random.randint(1000, 9999)}"
    password = CourierData.generate_random_string(10)
    first_name = CourierData.generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    with allure.step("Регистрация тестового курьера"):
        response = requests.post(Urls.CREATE_COURIER, json=payload)
        assert response.status_code == 201, f"Ошибка при создании курьера: {response.text}"

    yield (login, password, first_name)

    with allure.step("Удаление тестового курьера"):
        login_response = requests.post(Urls.LOGIN_COURIER, json={
            "login": login,
            "password": password
        })
        assert login_response.status_code == 200, f"Ошибка при логине курьера: {login_response.text}"
        courier_id = login_response.json().get("id")
        if courier_id:
            del_response = requests.delete(f"{Urls.DELETE_COURIER}{courier_id}")
            assert del_response.status_code == 200, f"Ошибка при удалении курьера: {del_response.text}"

@pytest.fixture
def registered_courier_with_id(registered_courier):
    login, password, _ = registered_courier

    with allure.step("Получение ID курьера"):
        response = requests.post(Urls.LOGIN_COURIER, json={
            "login": login,
            "password": password
        })
        assert response.status_code == 200, f"Ошибка при логине курьера: {response.text}"
        courier_id = response.json().get("id")
        assert courier_id is not None, "Не удалось получить ID курьера"

    yield (login, password, courier_id)

    with allure.step("Удаление курьера после теста"):
        del_response = requests.delete(f"{Urls.DELETE_COURIER}{courier_id}")
        assert del_response.status_code == 200, f"Ошибка при удалении курьера: {del_response.text}"





