import pytest
import allure
from data import UserData, UserResponse

# Логин пользователя:
# логин под существующим пользователем,
# логин с неверным логином и паролем.


class TestLoginUser:

    @allure.title("Успешная авторизация пользователя")
    def test_login_user_success(self, user, user_methods):
        user_methods.create_user(user[0])
        status_code, user_data, _ = user_methods.authorize_user(user[1])
        assert (
            not isinstance(user_data, str)
            and status_code == 200
            and user_data.get("success") == True
        ), f"{status_code}, message: {user_data}"

    @allure.title(
        "Ошибка при авторизации пользователя при невалидных логине и/или пароле"
    )
    @pytest.mark.parametrize(
        "params",
        [
            UserData.USER_DATA_INVALID_EMAIL_AND_PASSWORD,
            UserData.USER_DATA_INVALID_EMAIL,
            UserData.USER_DATA_INVALID_PASSWORD,
        ],
    )
    def test_login_user_with_invalid_data_fail(self, params, user_methods):
        status_code, user_data, _ = user_methods.authorize_user(params)
        assert (
            not isinstance(user_data, str)
            and status_code == 401
            and user_data == UserResponse.LOGIN_RESPONSE_ERROR_DATA
        ), f"{status_code}, message: {user_data}"
