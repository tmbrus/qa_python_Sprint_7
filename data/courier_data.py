import random
import string
import requests
import allure
from requests.exceptions import RequestException
from data.urls import Urls

class CourierData:
    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase + string.digits
        return ''.join(random.choice(letters) for _ in range(length))

    @staticmethod
    def generate_unique_login_password():
        """Генерирует уникальные данные курьера без регистрации"""
        login = f"test_{CourierData.generate_random_string(8)}_{random.randint(1000, 9999)}"
        password = CourierData.generate_random_string(10)
        first_name = CourierData.generate_random_string(10)
        return [login, password, first_name]

    @staticmethod
    def register_new_courier_and_return_login_password():
        """Регистрирует нового курьера и возвращает его данные"""
        login_pass = []
        try:
            login = f"test_{CourierData.generate_random_string(8)}_{random.randint(1000, 9999)}"
            password = CourierData.generate_random_string(10)
            first_name = CourierData.generate_random_string(10)

            response = requests.post(
                Urls.CREATE_COURIER,
                json={
                    "login": login,
                    "password": password,
                    "firstName": first_name
                },
                timeout=5
            )

            if response.status_code == 201:
                login_pass.extend([login, password, first_name])

        except RequestException as e:
            allure.attach(f"Request Error: {str(e)}", name="Courier Registration Error")
        except Exception as e:
            allure.attach(f"Unexpected Error: {str(e)}", name="Courier Registration Error")

        return login_pass

    @staticmethod
    def get_response_messages():
        """Возвращает стандартные сообщения от сервера"""
        return {
            "duplicate_login": "Этот логин уже используется. Попробуйте другой.",
            "account_not_found": "Учетная запись не найдена",
            "insufficient_data": "Недостаточно данных для входа",
            "created_success": {"ok": True},
            "missing_field": "Недостаточно данных для создания учетной записи"
        }

    @staticmethod
    def get_courier_payload(login=None, password=None, first_name=None):
        """Формирует payload для создания курьера"""
        payload = {}
        if login is not None:
            payload["login"] = login
        if password is not None:
            payload["password"] = password
        if first_name is not None:
            payload["firstName"] = first_name
        return payload