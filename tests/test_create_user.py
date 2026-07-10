import pytest

import allure
from api_client import StellarBurgersApiClient
from helpers import generate_user_data

class TestCreateUser:
    @allure.title("Создание пользователей")
    @allure.feature("Регистрация пользователей")
    @allure.story("Успешная регистрация нового пользователя")

    def test_register_new_user(self):  
        client = StellarBurgersApiClient()
        user_data = generate_user_data()

        with allure.step("Отправляем запрос на создание юзера"):  
            response = client.create_user(user_data)
            response_data = response.json()

        user_info = {
            "user_data": user_data,
            "registration_response": response_data
        }
        with allure.step("Проверяем данные в ответе"):
            assert user_info["registration_response"]["success"] is True
            assert "accessToken" in user_info["registration_response"]
            assert "refreshToken" in user_info["registration_response"]
            assert user_info["registration_response"]["user"]["email"] == user_info["user_data"]["email"]
            assert user_info["registration_response"]["user"]["name"] == user_info["user_data"]["name"]

 

    @allure.story("Попытка регистрации существующего пользователя")
    def test_register_existing_user(self,created_user):
        client = StellarBurgersApiClient()
        existing_user = created_user["user_data"]

        with allure.step("Отправляем запрос на создание юзера"):          
            response = client.create_user(existing_user)
            response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):
           assert response.status_code == 403
        with allure.step("Проверяем сообщение об ошибке"):
            assert response_data["success"] is False
            assert response_data["message"] == "User already exists"

    @allure.story("Попытка регистрации пользователя с пропущенными обязательными полями")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_register_missing_fields(self, missing_field):
        client = StellarBurgersApiClient()
        user_data = {
            "email": "test_user@test.ru",
            "password": "TestPassword123",
            "name": "TestName"
        }
        del user_data[missing_field]
        with allure.step("Отправляем запрос на создание юзера"):         
            response = client.create_user(user_data)
            response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 403
            
        with allure.step("Проверяем сообщение об ошибке"):
            response_data = response.json()
            assert response_data["success"] is False
            assert response_data["message"] == "Email, password and name are required fields"
