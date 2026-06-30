import pytest
import requests
import allure
from helpers import create_user

BASE_URL = "https://stellarburgers.education-services.ru/api/auth/register"

class TestCreateUser:
    @allure.title("Создание пользователей")
    @allure.feature("Регистрация пользователей")
    @allure.story("Успешная регистрация нового пользователя")

    def test_register_new_user(self,created_user):
        user_info = created_user

        with allure.step("Проверяем данные в ответе"):
            assert user_info["registration_response"]["success"] is True
            assert "accessToken" in user_info["registration_response"]
            assert "refreshToken" in user_info["registration_response"]
            assert user_info["registration_response"]["user"]["email"] == user_info["user_data"]["email"]
            assert user_info["registration_response"]["user"]["name"] == user_info["user_data"]["name"]

    @allure.story("Попытка регистрации существующего пользователя")
    def test_register_existing_user(self,created_user):
        user_info = created_user
        existing_user = user_info["user_data"]
        
        response = requests.post(BASE_URL,json=existing_user)
        
        response_data = response.json()
        with allure.step("Проверяем статус ответа"):
           assert response.status_code == 403
        with allure.step("Проверяем сообщение об ошибке"):
            assert response_data["success"] is False
            assert response_data["message"] == "User already exists"

    @allure.story("Попытка регистрации пользователя с пропущенными обязательными полями")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_register_missing_fields(self, missing_field):
        user_data = {
            "email": "test_user@test.ru",
            "password": "TestPassword123",
            "name": "TestName"
        }
        del user_data[missing_field]
        
        response = requests.post(BASE_URL, json=user_data)
        
        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 403
            
        with allure.step("Проверяем сообщение об ошибке"):
            response_data = response.json()
            assert response_data["success"] is False
            assert response_data["message"] == "Email, password and name are required fields"
