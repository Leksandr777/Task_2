import pytest
import allure
from api_client import StellarBurgersApiClient


@allure.title("Авторизация пользователей")
class TestLoginUser:

    @allure.feature("Авторизация пользователей")
    @allure.story("Успешная авторизация существующего пользователя")
    def test_login_success(self,created_user):
        client = StellarBurgersApiClient()
        user_data = created_user["user_data"]

        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        with allure.step("Логин"):        
            response = client.login_user(login_data)
            response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 200
            
        with allure.step("Проверяем тело ответа"):
            assert response_data["success"] is True
            assert "accessToken" in response_data
            assert "refreshToken" in response_data
            assert response_data["user"]["email"] == login_data["email"]

    @allure.story("Неполная информация для авторизации")
    @pytest.mark.parametrize("incorrect_field", ["email", "password"])
    def test_login_incorrect_fields(self, incorrect_field,created_user):

        client = StellarBurgersApiClient()
        user_data = created_user["user_data"]

        login_data = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        
        login_data[incorrect_field]=" "
        
        with allure.step(f"Отправляем запрос с некорректным значением в поле '{incorrect_field}'"):
            response = client.login_user(login_data)
            response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 401
        with allure.step("Проверяем тело ответа"):
            assert response_data["success"] is False
            assert response_data["message"] == "email or password are incorrect"