import pytest
import allure
from data import UserData, UserResponse


class TestChangeUserData:
    @pytest.mark.parametrize("test_name, params", UserData.CHANGE_USER_DATA)
    def test_change_user_data_with_auth_success(
        self, test_name, user_methods, user, params
    ):
        allure.dynamic.title(
            f"Именения данных авторизованного пользователя: {test_name}"
        )
        user_methods.create_user(user[0])
        _, _, accessToken = user_methods.authorize_user(user[1])
        status_code, user_data = user_methods.change_user(accessToken, data=params)
        assert (
            not isinstance(user_data, str)
            and status_code == 200
            and user_data.get("success") == True
        ), f"{status_code}, message: {user_data}"

    @pytest.mark.parametrize("test_name, params", UserData.CHANGE_USER_DATA)
    def test_change_user_data_without_auth_fail(
        self,
        test_name,
        user_methods,
        params,
    ):
        allure.dynamic.title(
            f"Изменение данных неавторизованного пользователя: {test_name}"
        )
        status_code, user_data = user_methods.change_user(data=params)
        assert (
            not isinstance(user_data, str)
            and status_code == 401
            and user_data == UserResponse.NOT_AUTH_ERROR
        ), f"{status_code}, message: {user_data}"
