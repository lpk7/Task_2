import pytest
from methods.user_methods import UserMethods
from methods.order_methods import OrderMethods
import helpers
from data import UserData

# from methods.order_methods import OrderMethods

# import helpers


@pytest.fixture(scope="function")
def user_methods(request):
    user_methods = UserMethods()
    return user_methods


@pytest.fixture(scope="function")
def user(user_methods):
    params = helpers.generate_new_user()
    auth_params = {"email": params["email"], "password": params["password"]}
    yield params, auth_params
    _, _, accessToken = user_methods.authorize_user(auth_params)
    user_methods.delete_user(accessToken)


@pytest.fixture(scope="function")
def order_methods(request):
    order_methods = OrderMethods()
    return order_methods


@pytest.fixture(scope="function")
def accessToken(user_methods):
    _, _, accessToken = user_methods.authorize_user(UserData.REGISTERED_USER_DATA)
    return accessToken
