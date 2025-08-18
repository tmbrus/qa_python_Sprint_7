import pytest
import allure
from data.courier_data import CourierData
from api.courier_api import CourierAPI

@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        login, password, first_name = CourierData.generate_unique_login_password()
        response = CourierAPI.create_courier(login, password, first_name)
        assert response.status_code == 201
        assert response.json() == CourierData.get_response_messages()["created_success"]

    @allure.title("Создание дубликата курьера")
    def test_create_duplicate_courier_fails(self, registered_courier):
        login, password, first_name = registered_courier
        response = CourierAPI.create_courier(login, password, first_name)
        messages = CourierData.get_response_messages()
        assert response.status_code == 409
        assert response.json()["message"] == messages["duplicate_login"]

    @allure.title("Создание курьера без обязательных полей")
    @pytest.mark.parametrize("missing_field,expected_status,expected_response", [
        ("login", 400, {"code": 400, "message": CourierData.get_response_messages()["missing_field"]}),
        ("password", 400, {"code": 400, "message": CourierData.get_response_messages()["missing_field"]}),
        ("firstName", 201, {"ok": True})
    ])
    def test_create_courier_missing_field(self, missing_field, expected_status, expected_response):
        courier_data = CourierData.generate_unique_login_password()
        payload = {
            "login": courier_data[0],
            "password": courier_data[1],
            "firstName": courier_data[2]
        }
        del payload[missing_field]

        login = payload.get("login")
        password = payload.get("password")
        first_name = payload.get("firstName")

        response = CourierAPI.create_courier(
            login=login,
            password=password,
            first_name=first_name
        )

        assert response.status_code == expected_status
        assert response.json() == expected_response