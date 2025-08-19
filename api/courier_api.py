import requests
import allure
from data.urls import Urls

class CourierAPI:
    @staticmethod
    @allure.step("Создать курьера")
    def create_courier(login, password, first_name):
        payload = {
            "login": login,
            "password": password
        }
        if first_name is not None:
            payload["firstName"] = first_name
        return requests.post(Urls.CREATE_COURIER, json=payload)

    @staticmethod
    @allure.step("Авторизовать курьера")
    def login_courier(login, password):
        payload = {
            "login": login,
            "password": password
        }
        return requests.post(Urls.LOGIN_COURIER, json=payload)

    @staticmethod
    @allure.step("Удалить курьера")
    def delete_courier(courier_id):
        return requests.delete(f"{Urls.DELETE_COURIER}{courier_id}")