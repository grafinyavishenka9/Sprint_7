import allure
from methods.order_methods import OrderMethods

class TestGetListOfOrders:

    @allure.title("Тестируем, что в тело ответа возвращается список заказов")
    def test_get_list_of_orders_orders_is_in_body(self):
        response = OrderMethods.get_list_of_orders()
        assert response.status_code == 200
        assert "orders" in response.json()
        