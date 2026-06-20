import helpers


class UserData:
    NOT_FULL_USER_DATA = [
        ({"email": "duufplbmbu@gmail.com", "password": "wdeovhoiub"}),
        ({"email": "duufplbmbu@gmail.com", "name": "yfaqyostzq"}),
        ({"password": "wdeovhoiub", "name": "yfaqyostzq"}),
    ]
    REGISTERED_USER_DATA = {"email": "burger@gmail.com", "password": "123456"}
    CHANGE_USER_DATA = [
        ({"test_name": "Изменение имени"}, {"name": "IdontLikeBurger"}),
        ({"test_name": "Изменение email"}, {"email": helpers.generate_new_email()}),
        ({"test_name": "Изменение пароля"}, {"password": "qwerty123456"}),
        (
            {"test_name": "Изменение всех полей"},
            {
                "email": helpers.generate_new_email(),
                "password": "1234343456",
                "name": "123ILikeBurger321",
            },
        ),
    ]
    USER_DATA_INVALID_EMAIL = {"email": "buger@gmail.com", "password": "123456"}
    USER_DATA_INVALID_PASSWORD = {"email": "burger@gmail.com", "password": "12345456"}
    USER_DATA_INVALID_EMAIL_AND_PASSWORD = {
        "email": "buger@gmail.com",
        "password": "123wew456",
    }


class UserResponse:
    REGISTRATION_RESPONSE_ERROR_EXIST_USER = {
        "success": False,
        "message": "User already exists",
    }
    REGISTRATION_RESPONSE_ERROR_REQUIRED_FIELDS = {
        "success": False,
        "message": "Email, password and name are required fields",
    }
    LOGIN_RESPONSE_ERROR_DATA = {
        "success": False,
        "message": "email or password are incorrect",
    }

    NOT_AUTH_ERROR = {"success": False, "message": "You should be authorised"}


class IngregientsData:
    INGREDIENT_LIST = {
        "ingredients": [
            "61c0c5a71d1f82001bdaaa6d",
            "61c0c5a71d1f82001bdaaa71",
            "61c0c5a71d1f82001bdaaa73",
            "61c0c5a71d1f82001bdaaa76",
        ]
    }

    INVALID_INGREDIENT_LIST = {
        "ingredients": [
            "61c0c5a71d2f82001bdaaa6d",
            "61c0c5a71d1f82061bdaaa71",
            "61c0c5a71d1f82001b9aaa73",
            "61c0c5a71d1f82001bdaaa7",
        ]
    }


class OrderResponse:
    INVALID_INGREDIENT_ID_ERROR = "<title>Error</title>"

    ORDER_WITHOUT_INGREDIENT_ERROR = {
        "success": False,
        "message": "Ingredient ids must be provided",
    }
