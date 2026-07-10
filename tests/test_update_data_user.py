
import pytest
import allure
import random
from api_client import StellarBurgersApiClient


@allure.title("Обновление данных пользователя")
class TestUpdateDataUser:
    
    @allure.feature("Обновление данных пользователя")
    @allure.story("Успешное обновление данных авторизованным пользователем")
    def test_update_data_user_success(self,created_user):

        client = StellarBurgersApiClient()
        tokens = created_user["registration_response"]
        
        new_name = "NewName"
        new_email = f"new_user_{random.randint(1, 10000)}@test.ru"
        
        headers = {"Authorization": f"{tokens['accessToken']}"}
        update_data = {
            "name": new_name,
            "email": new_email
        }
        
        with allure.step("Отправляем PATCH для обновления данных"):
            response = client.update_user(headers, update_data)
            response_data = response.json()

        with allure.step("Проверяем статус ответа"):        
            assert response.status_code == 200
        with allure.step("Проверяем тело ответа"):
            assert response_data["success"] is True
            assert response_data["user"]["name"] == new_name
            assert response_data["user"]["email"] == new_email

    @allure.story("Попытка обновления данных пользователя без авторизации")
    def test_update_without_auth(self,created_user):

        client = StellarBurgersApiClient()
        tokens = created_user["registration_response"]        
        new_name = "NewName"
        new_email = f"new_user_{random.randint(1, 10000)}@test.ru"
        

        update_data = {
            "name": new_name,
            "email": new_email
        }
        
        with allure.step("Отправляем PATCH без заголовка авторизации"):
            response = client.update_user({}, update_data)
            response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):          
            assert response.status_code == 401
        with allure.step("Проверяем тело ответа"):
            assert response_data["success"] is False
            assert response_data["message"] == "You should be authorised"
