import allure
from generators import *
from methods.courier_methods import CourierMethods


class TestCourierLogin:

    @allure.title("Тестируем, что курьер успешно логинится")
    def test_courier_login_success(self, courier_login):
        credentials = courier_login
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 200
        assert response.json() == {"id": int(f"{courier_id}")}
 
    @allure.title("Тестируем, что курьер успешно логинится,если передать обязательные поля")
    def test_courier_login_with_all_credentials_success(self, courier_login):
        credentials = courier_login
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 200
        assert response.json() == {"id": int(f"{courier_id}")}

    @allure.title("Тестируем, что курьер не может залогиниться, если передать неправильный логин")
    def test_courier_login_with_wrong_login_return_error(self, courier_login):
        credentials = courier_login
        credentials["login"] = "abcdfdgdgdfbfb"
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 404
        assert response.json() == {"message": "Учетная запись не найдена"}

    @allure.title("Тестируем, что курьер не может залогиниться, если передать неправильный пароль")
    def test_courier_login_with_wrong_password_return_error(self, courier_login):
        credentials = courier_login
        credentials["password"] = "sfgsgdggdrggrrg"
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 404
        assert response.json() == {"message": "Учетная запись не найдена"}

    @allure.title("Тестируем, что курьер не может залогиниться, если передать пустой логин")
    def test_courier_login_without_login_return_error(self, courier_login):
        credentials = courier_login
        credentials["login"] = ""
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 400
        assert response.json() == {"message":  "Недостаточно данных для входа"}

    @allure.title("Тестируем, что курьер не может залогиниться, если передать пустой пароль")
    def test_courier_login_without_password_return_error(self, courier_login):
        credentials = courier_login
        credentials["password"] = ""
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 400
        assert response.json() == {"message":  "Недостаточно данных для входа"}

    @allure.title("Тестируем, что курьер не может залогиниться, если передать неправильные логин и пароль")
    def test_courier_login_with_wrong_credentials_return_error(self, courier_login):
        credentials = courier_login
        credentials["login"] = "fdgdgdhdfh"
        credentials["password"] = "rqfhjfhdkhhfk"
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 404
        assert response.json() == {"message": "Учетная запись не найдена"}

    @allure.title("Тестируем, что при успешном логине, возвращается id")
    def test_courier_login_succes_return_id(self, courier_login):
        credentials = courier_login
        response = CourierMethods.courier_login(credentials)
        courier_id = response.json().get("id")
        assert response.status_code == 200
        assert response.json() == {"id": int(f"{courier_id}")}
