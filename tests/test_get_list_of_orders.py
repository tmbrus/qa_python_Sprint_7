import allure
import pytest
from api.order_api import OrderAPI


@allure.feature("Получение списка заказов")
class TestGetListOfOrders:
    @allure.title("Получение списка заказов")
    @allure.story("Позитивный сценарий")
    def test_get_orders_list_returns_list(self):
        response = OrderAPI.get_orders_list()

        assert response.status_code == 200
        response_json = response.json()

        assert isinstance(response_json["orders"], list)
        assert len(response_json["orders"]) > 0

        # Проверяем структуру первого заказа
        first_order = response_json["orders"][0]
        assert "id" in first_order
        assert "track" in first_order
        assert "status" in first_order

    @allure.title("Получение списка заказов с лимитом")
    @allure.story("Позитивный сценарий")
    @pytest.mark.parametrize("limit", [1, 5, 10])
    def test_get_orders_list_with_limit(self, limit):
        response = OrderAPI.get_orders_list(limit=limit)

        assert response.status_code == 200
        response_json = response.json()
        assert len(response_json["orders"]) <= limit