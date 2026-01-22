import requests
from url import URL
import allure

class CourierMethods:

    @staticmethod
    def courier_creation(credentials):
        with allure.step("Создаём курьера"):
            return requests.post(URL.COURIER_CREATION_URL, json = credentials)
      
    @staticmethod
    def courier_login(credentials):
        with allure.step("Логин курьера"):
            return requests.post(URL.COURIER_LOGIN_URL, json = credentials)

    @staticmethod
    def courier_delete(credentials):
        with allure.step("Удаляем курьера"):
            return requests.delete(URL.COURIER_DELETE_URL + f"/{credentials}")
