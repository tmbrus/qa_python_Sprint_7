import pytest
import allure
from data.courier_data import CourierData
from api.courier_api import CourierAPI

@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.title('Успешная авторизация курьера')
    def test_login_courier_success(self, registered_courier_with_id):
        login, password, courier_id = registered_courier_with_id
        response = CourierAPI.login_courier(login, password)
        assert response.status_code == 200
        assert response.json()["id"] == courier_id

    @allure.title('Ошибка авторизации с неверным паролем')
    def test_login_courier_wrong_password_fails(self, registered_courier):
        login, password, _ = registered_courier
        response = CourierAPI.login_courier(login, "wrong_password")
        messages = CourierData.get_response_messages()
        assert response.status_code == 404
        assert response.json()["message"] == messages["account_not_found"]

    @allure.title('Ошибка авторизации без обязательных полей')
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_missing_field_fails(self, registered_courier, missing_field):
        login, password, _ = registered_courier
        payload = {"login": login, "password": password}
        payload[missing_field] = ""
        response = CourierAPI.login_courier(**payload)
        messages = CourierData.get_response_messages()
        assert response.status_code == 400
        assert response.json()["message"] == messages["insufficient_data"]