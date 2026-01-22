import allure
from generators import *
from methods.courier_methods import CourierMethods


class TestCourierCreation:

    @allure.title("Тестируем, что курьер успешно создаётся")
    def test_courier_creation_success(self, courier_creation):
        credentials = courier_creation
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Тестируем, что нельзя создать двух одинаковых курьеров")
    def test_courier_creation_with_same_credentials_not_possible(self, courier_creation):
        credentials = courier_creation
        response = CourierMethods.courier_creation(credentials)
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 409
        assert response.json() == {"message": "Этот логин уже используется"}

    @allure.title("Тестируем, что чтобы создать курьера, нужно передать в ручку все обязательные поля")
    def test_courier_creation_with_all_credentials_success(self, courier_creation):
        credentials = courier_creation
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Тестируем, что запрос на создание курьера возвращает правильный код ответа")
    def test_courier_creation_return_right_status_code(self, courier_creation):
        credentials = courier_creation
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title('Тестируем, что успешный запрос на создание курьера возвращает правильное тело запроса')
    def test_courier_creation_return_right_message_body(self, courier_creation):
        credentials = courier_creation
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Тестируем, что создание курьера с пустым логином возвращает ошибку")
    def test_courier_creation_without_login_return_error(self, courier_creation):
        credentials = courier_creation
        credentials["login"] = ""
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 400
        assert response.json() == {"message": "Недостаточно данных для создания учетной записи"}

    @allure.title("Тестируем, что создание курьера с пустым паролем возвращает ошибку")
    def test_courier_creation_without_password_return_error(self, courier_creation):
        credentials = courier_creation
        credentials["password"] = ""
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 400
        assert response.json() == {"message": "Недостаточно данных для создания учетной записи"}

    @allure.title("Тестируем, что создание курьера с пустым именем возвращает ошибку")
    def test_courier_creation_without_firstName_return_error(self, courier_creation):
        credentials = courier_creation
        credentials["firstName"] = ""
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 400
        assert response.json() == {"message": "Недостаточно данных для создания учетной записи"}

    @allure.title("Тестируем, что создание курьера с уже существующим логином возвращает ошибку")
    def test_courier_creation_with_same_login_not_possible(self, courier_creation):
        credentials = courier_creation
        response = CourierMethods.courier_creation(credentials)
        response = CourierMethods.courier_creation(credentials)
        assert response.status_code == 409
        assert response.json() == {"message": "Этот логин уже используется"}
                