import requests
import allure
from helpers import create_user
from helpers import get_ingredients


BASE_ORDERS_URL = "https://stellarburgers.education-services.ru/api/orders"

@allure.title("Создание заказа")
class TestCreateOrder:
    
    @allure.feature("Создание заказа")
    @allure.story("Успешное создание заказа с авторизацией")
    def test_create_order_with_auth(self,created_user):

        user_data = created_user["user_data"]
        tokens = created_user["registration_response"]
        
        ingredients = get_ingredients()
        ingredient_ids = [ingredient["_id"] for ingredient in ingredients]
        

        headers = {
            "Authorization": f"{tokens['accessToken']}"
        }
        order_data = {
            "ingredients": [ingredient_ids[0], ingredient_ids[1]]
        }
        
        response = requests.post(BASE_ORDERS_URL, json=order_data, headers=headers)
        response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 200
            
        with allure.step("Проверяем данные заказа"):
            assert response_data["success"] is True
            assert "number" in response_data["order"]
    
    @allure.story("Попытка создания заказа без авторизации")
    def test_create_order_without_auth(self):

        
        ingredients = get_ingredients()
        ingredient_ids = [ingredient["_id"] for ingredient in ingredients]
        


        order_data = {
            "ingredients": [ingredient_ids[0], ingredient_ids[1]]
        }
        
        response = requests.post(BASE_ORDERS_URL, json=order_data)
        response_data = response.json()

        with allure.step("Проверяем статус ответа"):       
            assert response.status_code == 401
        with allure.step("Проверяем данные ответа"):
            assert response_data["success"] is False
            assert response_data["message"] == "You should be authorised"

    @allure.story("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self,created_user):

        user_data = created_user["user_data"]

        tokens = created_user["registration_response"]
        headers = {
            "Authorization": f"{create_user()['registration_response']['accessToken']}"
        }
        
        response = requests.post(BASE_ORDERS_URL, json={}, headers=headers)
        response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):  
            assert response.status_code == 400
        with allure.step("Проверяем данные ответа"):
            assert response_data["success"] is False
            assert response_data["message"] == "Ingredient ids must be provided"

    @allure.story("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient(self,created_user):
        user_data = created_user["user_data"]
        tokens = created_user["registration_response"]
        
        headers = {
            "Authorization": f"{tokens['accessToken']}"
        }
        order_data = {
            "ingredients": ["hash"]
        }
        
        response = requests.post(BASE_ORDERS_URL, json=order_data, headers=headers)

        with allure.step("Проверяем статус ответа"):          
            assert response.status_code == 500