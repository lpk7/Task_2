import allure
from data import IngregientsData, UserResponse


class TestGetOrders:
    @allure.title("Получение списка заказов авторизованным пользователем")
    def test_get_orders_auth_user_success(self, accessToken, order_methods):
        _, order_data1 = order_methods.create_order(
            token=accessToken, params=IngregientsData.INGREDIENT_LIST
        )
        order_number = order_data1.get("order").get("number")
        status_code, order_data = order_methods.get_order(token=accessToken)
        filtered_orders = list(
            filter(lambda x: x["number"] == order_number, order_data.get("orders", []))
        )
        assert (
            isinstance(order_data, dict)
            and status_code == 200
            and filtered_orders[0].get("number") == order_number
        ), f"{status_code}, message: {order_data}"

    @allure.title("Получение списка заказов неавторизованным пользователем")
    def test_get_orders_without_auth_fail(self, order_methods):
        order_methods.create_order(params=IngregientsData.INGREDIENT_LIST)
        status_code, order_data = order_methods.get_order()
        assert (
            not isinstance(order_data, str)
            and status_code == 401
            and order_data == UserResponse.NOT_AUTH_ERROR
        ), f"{status_code}, message: {order_data}"
