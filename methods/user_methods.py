import allure
import requests
import json
import urls
import helpers


class UserMethods:
    @allure.step("Регистрация пользователя")
    def create_user(self, params=None):
        if params is None:
            params = helpers.generate_new_user()
        response = requests.post(f"{urls.BASE_URL}{urls.AUTH_URL}", data=params)
        try:
            return response.status_code, response.json(), params
        except json.decoder.JSONDecodeError:
            return response.status_code, response.text, params

    @allure.step("Авторизация пользователя")
    def authorize_user(self, params):
        response = requests.post(f"{urls.BASE_URL}{urls.LOGIN_URL}", data=params)
        try:
            data = response.json()
            accessToken = data.get("accessToken")
            return response.status_code, data, accessToken
        except json.decoder.JSONDecodeError:
            return response.status_code, response.text

    @allure.step("Удаление пользователя")
    def delete_user(self, accessToken):
        response = requests.delete(
            f"{urls.BASE_URL}{urls.USER_URL}", headers={"authorization": accessToken}
        )
        try:
            return response.status_code, response.json()
        except json.decoder.JSONDecodeError:
            return response.status_code, response.text

    @allure.step("Изменение данных пользователя")
    def change_user(self, accessToken=None, data=None):
        response = requests.patch(
            f"{urls.BASE_URL}{urls.USER_URL}",
            data,
            headers={"authorization": accessToken},
        )
        try:
            return response.status_code, response.json()
        except json.decoder.JSONDecodeError:
            return response.status_code, response.text
