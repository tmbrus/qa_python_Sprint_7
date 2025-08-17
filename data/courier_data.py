import random
import string
import requests
import allure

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

            payload = {
                "login": login,
                "password": password,
                "firstName": first_name
            }

            response = requests.post(
                'https://qa-scooter.praktikum-services.ru/api/v1/courier',
                json=payload,
                timeout=5
            )

            if response.status_code == 201:
                login_pass.extend([login, password, first_name])

        except Exception as e:
            allure.attach(f"Error: {str(e)}", name="Courier Registration Error")

        return login_pass

    @staticmethod
    def get_courier_payload(login=None, password=None, first_name=None):
        payload = {}
        if login is not None:
            payload["login"] = login
        if password is not None:
            payload["password"] = password
        if first_name is not None:
            payload["firstName"] = first_name
        return payload