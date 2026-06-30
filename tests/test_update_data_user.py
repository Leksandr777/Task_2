import pytest
import requests
import allure
from helpers import create_user
import random


BASE_USER_URL = "https://stellarburgers.education-services.ru/api/auth/user"
@allure.title("Обновление данных пользователя")
class TestUpdateDataUser:
    
    @allure.feature("Обновление данных пользователя")
    @allure.story("Успешное обновление данных авторизованным пользователем")
    def test_update_data_user_success(self,created_user):

        user_data = created_user["user_data"]
        tokens = created_user["registration_response"]
        
        new_name = "NewName"
        new_email = f"new_user_{random.randint(1, 10000)}@test.ru"
        
        headers = {"Authorization": f"{tokens['accessToken']}"}
        update_data = {
            "name": new_name,
            "email": new_email
        }
        
        response = requests.patch(BASE_USER_URL, json=update_data, headers=headers)
        response_data = response.json()

        with allure.step("Проверяем статус ответа"):        
            assert response.status_code == 200
        with allure.step("Проверяем тело ответа"):
            assert response_data["success"] is True
            assert response_data["user"]["name"] == new_name
            assert response_data["user"]["email"] == new_email

    @allure.story("Попытка обновления данных пользователя без авторизации")
    def test_update_without_auth(self,created_user):

        user_data = created_user["user_data"]
        tokens = created_user["registration_response"]        
        new_name = "NewName"
        new_email = f"new_user_{random.randint(1, 10000)}@test.ru"
        

        update_data = {
            "name": new_name,
            "email": new_email
        }
        
        response = requests.patch(BASE_USER_URL, json=update_data)
        response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):          
            assert response.status_code == 401
        with allure.step("Проверяем тело ответа"):
            assert response_data["success"] is False
            assert response_data["message"] == "You should be authorised"
