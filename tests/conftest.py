import pytest
from generators import *
from data import *
from methods.courier_methods import CourierMethods


@pytest.fixture(scope = "function")
def courier_creation():
    credentials = generate_courier_credentials()
    yield credentials
    credentials.pop("firstName")
    login_response = CourierMethods.courier_login(credentials)
    courier_id = login_response.json().get("id")
    delete_response = CourierMethods.courier_delete(courier_id)
    
@pytest.fixture(scope = "function")
def courier_login():
    credentials = generate_courier_credentials()
    CourierMethods.courier_creation(credentials)
    credentials.pop("firstName")
    yield credentials
    login_response = CourierMethods.courier_login(credentials)
    courier_id = login_response.json().get("id")
    delete_response = CourierMethods.courier_delete(courier_id)

@pytest.fixture(scope = "function")
def order_creation():
    credentials = DataForOrderCreation.CREATE_ORDER_DATA
    yield credentials
