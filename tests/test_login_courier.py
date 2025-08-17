import pytest
import requests
import allure
from data.urls import Urls

@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.title('Авторизация курьера')
    @allure.description('Проверка получения ID курьера при авторизации с корректным login и password (код - 200 и ID)')
    @pytest.mark.flaky(reruns=2, reruns_delay=2)
    def test_login_courier_success(self, registered_courier):
        login, password = registered_courier[0], registered_courier[1]
        payload = {
            "login": login,
            "password": password
        }
        response = requests.post(Urls.LOGIN_COURIER, json=payload)

        assert response.status_code == 200
        assert 'id' in response.json()

    @allure.title('Авторизация курьера не пройдена при отправке неверного password')
    @allure.description('Проверка отправки неверного password при авторизации курьера (код - 404 и "message": "Учетная запись не найдена")')
    @pytest.mark.flaky(reruns=2, reruns_delay=2)
    def test_login_courier_wrong_password_fails(self, registered_courier):
        login = registered_courier[0]
        payload = {
            "login": login,
            "password": "wrong_password"
        }
        response = requests.post(Urls.LOGIN_COURIER, json=payload)

        assert response.status_code == 404
        assert response.json() == {"code": 404, "message": "Учетная запись не найдена"}, "Неверное содержимое ответа."

    @allure.title('Авторизация курьера не пройдена при отсутствии обязательных полей')
    @allure.description('Проверка авторизации курьера без обязательных полей (код - 400 и "message": "Недостаточно данных для входа")')
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_missing_field_fails(self, registered_courier, missing_field):
        login, password = registered_courier[0], registered_courier[1]
        payload = {
            "login": login,
            "password": password,
        }
        payload[missing_field] = ""
        response = requests.post(Urls.LOGIN_COURIER, json=payload)

        assert response.status_code == 400
        assert response.json() == {"code": 400,
                                   "message": "Недостаточно данных для входа"}, "Неверное содержимое ответа."
