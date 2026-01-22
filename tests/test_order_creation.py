import pytest
import allure
from methods.order_methods import OrderMethods


class TestOrderCreation:

    @allure.title("Тестируем создание заказа с разными цветами самоката")
    @pytest.mark.parametrize('color', (["BLACK"], ["GREY"], ["BLACK", "GREY"], []))
    def test_order_creation_with_different_color(self, order_creation, color):
        CREATE_ORDER_DATA = order_creation
        CREATE_ORDER_DATA["color"] = color
        response = OrderMethods.order_creation(CREATE_ORDER_DATA)
        order_id = response.json().get("track")
        assert response.status_code == 201
        assert response.json() == {"track": int(f"{order_id}")}

    @allure.title("Тестируем, что при создании заказа в теле возвращается track")
    def test_order_creation_track_is_in_body(self, order_creation):
        CREATE_ORDER_DATA = order_creation
        response = OrderMethods.order_creation(CREATE_ORDER_DATA)
        assert response.status_code == 201
        assert "track" in response.json()
