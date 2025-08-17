import allure
import pytest
import requests
from data.urls import Urls


@allure.feature("Получение списка заказов")
class TestGetListOfOrders:
    @allure.title("Получение списка заказов")
    @allure.story("Позитивный сценарий")
    def test_get_orders_list_returns_list(self):
        with allure.step("Отправка запроса на получение списка заказов"):
            response = requests.get(Urls.GET_ORDERS_LIST)

        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            response_json = response.json()
            allure.attach(
                str(response_json),
                name="Response",
                attachment_type=allure.attachment_type.JSON
            )

            assert isinstance(response_json["orders"], list)
            assert len(response_json["orders"]) > 0

            # Проверка структуры первого заказа
            if len(response_json["orders"]) > 0:
                first_order = response_json["orders"][0]
                assert "id" in first_order
                assert "track" in first_order
                assert "status" in first_order

    @allure.title("Получение списка заказов с лимитом")
    @allure.story("Позитивный сценарий")
    @pytest.mark.parametrize("limit", [1, 5, 10])
    def test_get_orders_list_with_limit(self, limit):
        with allure.step(f"Отправка запроса с лимитом {limit}"):
            params = {"limit": limit}
            response = requests.get(Urls.GET_ORDERS_LIST, params=params)

        with allure.step("Проверка ответа"):
            assert response.status_code == 200
            response_json = response.json()
            assert len(response_json["orders"]) <= limit