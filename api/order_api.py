import requests
import allure
from data.urls import Urls

class OrderAPI:
    @staticmethod
    @allure.step("Создать заказ")
    def create_order(order_data):
        return requests.post(Urls.CREATE_ORDER, json=order_data)

    @staticmethod
    @allure.step("Получить список заказов")
    def get_orders_list(limit=None):
        """Добавляем поддержку параметра limit"""
        params = {}
        if limit is not None:
            params["limit"] = limit
        return requests.get(Urls.GET_ORDERS_LIST, params=params)

