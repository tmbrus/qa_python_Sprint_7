import allure
import pytest
from data.order_data import OrderData
from api.order_api import OrderAPI  # Заменяем прямой импорт requests

@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с разными цветами")
    @pytest.mark.parametrize("color", ["BLACK", "GREY", ["BLACK", "GREY"], None])
    def test_create_order_with_colors(self, color):
        payload = OrderData.get_order_payload(color)
        response = OrderAPI.create_order(payload)

        assert response.status_code == 201
        assert "track" in response.json()