import pytest
import requests
import allure
from data.urls import Urls
from data.order_data import OrderData


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с разными цветами")
    @pytest.mark.parametrize("color", ["BLACK", "GREY", ["BLACK", "GREY"], None])
    def test_create_order_with_colors(self, color):
        payload = OrderData.get_order_payload(color)
        response = requests.post(Urls.CREATE_ORDER, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()