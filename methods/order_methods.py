import requests
from url import URL
import allure

class OrderMethods:

    @staticmethod
    def order_creation(credentials):
        with allure.step("Создаём заказ"):
            return requests.post(URL.ORDER_CREATE_URL, json = credentials)
      
    @staticmethod
    def get_list_of_orders():
        with allure.step("Получаем список заказов"):
            return requests.get(URL.GET_LIST_OF_ORDERS_URL)
    