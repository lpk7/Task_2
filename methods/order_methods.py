import allure
import requests
import json
import urls
import helpers


class OrderMethods:
    @allure.step("Создание заказа")
    def create_order(self, params=None, token=None):
        response = requests.post(
            f"{urls.BASE_URL}{urls.ORDERS_URL}",
            data=params,
            headers={"authorization": token},
        )
        try:
            return response.status_code, response.json()
        except json.decoder.JSONDecodeError:
            return response.status_code, response.text

    @allure.step("Получение списка заказов пользователя")
    def get_order(self, token=None):
        response = requests.get(
            f"{urls.BASE_URL}{urls.ORDERS_URL}", headers={"authorization": token}
        )
        try:
            return response.status_code, response.json()
        except json.decoder.JSONDecodeError:
            return response.status_code, response.text
