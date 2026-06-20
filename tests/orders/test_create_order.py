import allure
from data import OrderResponse, IngregientsData, UserData


class TestCreateOrder:
    @allure.title("Успешное создание заказа")
    def test_create_order_success(self, accessToken, order_methods):
        status_code, order_data = order_methods.create_order(
            token=accessToken, params=IngregientsData.INGREDIENT_LIST
        )
        assert (
            not isinstance(order_data, str)
            and status_code == 200
            and order_data.get("order").get("owner").get("email")
            == UserData.REGISTERED_USER_DATA["email"]
        ), f"{status_code}, message: {order_data}"

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingregients_fail(self, accessToken, order_methods):
        status_code, order_data = order_methods.create_order(token=accessToken)
        assert (
            not isinstance(order_data, str)
            and status_code == 400
            and order_data == OrderResponse.ORDER_WITHOUT_INGREDIENT_ERROR
        ), f"{status_code}, message: {order_data}"

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self, order_methods):
        status_code, order_data = order_methods.create_order(
            params=IngregientsData.INGREDIENT_LIST
        )
        assert (
            not isinstance(order_data, str)
            and status_code == 200
            and order_data.get("order").get("owner") not in order_data
        ), f"{status_code}, message: {order_data}"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingregients_hash_fail(
        self, accessToken, order_methods
    ):
        status_code, order_data = order_methods.create_order(
            token=accessToken, params=IngregientsData.INVALID_INGREDIENT_LIST
        )
        assert (
            isinstance(order_data, str)
            and status_code == 500
            and OrderResponse.INVALID_INGREDIENT_ID_ERROR in order_data
        ), f"{status_code}, message: {order_data}"
