import pytest
import allure
from data import UserResponse, UserData


class TestCreateUser:
    @allure.title("Успешная регистрация нового пользователя")
    def test_create_new_user_success(self, user_methods, user):
        status_code, user_data, _ = user_methods.create_user(user[0])
        assert (
            not isinstance(user_data, str)
            and status_code == 200
            and user_data.get("success") == True
        ), f"{status_code}, message: {user_data}"

    @allure.title("Ошибка при регистрации пользователя, который уже зарегистрирован")
    def test_create_registered_user_fail(self, user, user_methods):
        user_methods.create_user(user[0])
        status_code, user_data, _ = user_methods.create_user(user[0])
        assert (
            not isinstance(user_data, str)
            and status_code == 403
            and user_data == UserResponse.REGISTRATION_RESPONSE_ERROR_EXIST_USER
        ), f"{status_code}, message: {user_data}"

    @allure.title("Ошибка при регистрации пользователя при отправке неполных данных")
    @pytest.mark.parametrize("users_data", UserData.NOT_FULL_USER_DATA)
    def test_create_user_without_required_fields_fail(self, users_data, user_methods):
        status_code, user_data, _ = user_methods.create_user(users_data)
        assert (
            not isinstance(user_data, str)
            and status_code == 403
            and user_data == UserResponse.REGISTRATION_RESPONSE_ERROR_REQUIRED_FIELDS
        ), f"{status_code}, message: {user_data}"
