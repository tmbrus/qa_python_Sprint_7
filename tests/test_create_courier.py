import pytest
import requests
import allure
from data.urls import Urls
from data.courier_data import CourierData

@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        courier_data = CourierData.generate_unique_login_password()
        payload = {
            "login": courier_data[0],
            "password": courier_data[1],
            "firstName": courier_data[2]
        }

        response = requests.post(Urls.CREATE_COURIER, json=payload)
        assert response.status_code == 201, f"Фактический статус код: {response.status_code}, ответ: {response.text}"
        assert response.json() == {"ok": True}

        # Удаление созданного курьера
        login_response = requests.post(Urls.LOGIN_COURIER, json={
            "login": courier_data[0],
            "password": courier_data[1]
        })
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(f"{Urls.DELETE_COURIER}{courier_id}")

    @allure.title("Создание дубликата курьера")
    def test_create_duplicate_courier_fails(self):
        courier_data = CourierData.generate_unique_login_password()
        payload = {
            "login": courier_data[0],
            "password": courier_data[1],
            "firstName": courier_data[2]
        }

        # Первое создание - должно быть успешным
        create_response = requests.post(Urls.CREATE_COURIER, json=payload)
        assert create_response.status_code == 201

        # Второе создание - должно вернуть ошибку
        response = requests.post(Urls.CREATE_COURIER, json=payload)
        assert response.status_code == 409
        assert response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

        # Удаление созданного курьера
        login_response = requests.post(Urls.LOGIN_COURIER, json={
            "login": courier_data[0],
            "password": courier_data[1]
        })
        courier_id = login_response.json().get("id")
        if courier_id:
            requests.delete(f"{Urls.DELETE_COURIER}{courier_id}")

    @allure.title("Создание курьера без обязательных полей")
    @pytest.mark.parametrize("missing_field,expected_status",
                             [("login", 400),
                              ("password", 400),
                              ("firstName", 201)])
    def test_create_courier_missing_field_fails(self, missing_field, expected_status):
        courier_data = CourierData.generate_unique_login_password()
        payload = {
            "login": courier_data[0],
            "password": courier_data[1],
            "firstName": courier_data[2]
        }
        del payload[missing_field]

        response = requests.post(Urls.CREATE_COURIER, json=payload)
        assert response.status_code == expected_status, f"Фактический статус код: {response.status_code}, ответ: {response.text}"

        # Удаление созданного курьера, если он был создан
        if response.status_code == 201:
            login_response = requests.post(Urls.LOGIN_COURIER, json={
                "login": courier_data[0],
                "password": courier_data[1]
            })
            if login_response.status_code == 200:
                courier_id = login_response.json().get("id")
                if courier_id:
                    requests.delete(f"{Urls.DELETE_COURIER}{courier_id}")