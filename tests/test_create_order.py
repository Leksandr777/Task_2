import pytest
import allure
from api_client import StellarBurgersApiClient



@allure.title("Создание заказа")
class TestCreateOrder:
    
    @allure.feature("Создание заказа")
    @allure.story("Успешное создание заказа с авторизацией")
    def test_create_order_with_auth(self,created_user):

        client = StellarBurgersApiClient()
        tokens = created_user["registration_response"]
        
        ingredients_response = client.get_ingredients()
        ingredients = ingredients_response.json()["data"]
        ingredient_ids = [ingredient["_id"] for ingredient in ingredients]
        

        headers = {"Authorization": f"{tokens['accessToken']}"}
        order_data = {
            "ingredients": [ingredient_ids[0], ingredient_ids[1]]
        }
        with allure.step("Отправляем запрос на создание заказа"):       
            response = client.create_order(headers, order_data["ingredients"])
            response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):
            assert response.status_code == 200
            
        with allure.step("Проверяем данные заказа"):
            assert response_data["success"] is True
            assert "number" in response_data["order"]
    
    @allure.story("Попытка создания заказа без авторизации")
    def test_create_order_without_auth(self):
        client = StellarBurgersApiClient()
        
        ingredients_response = client.get_ingredients()
        ingredients = ingredients_response.json()["data"]
        ingredient_ids = [ingredient["_id"] for ingredient in ingredients]

        order_data = {
            "ingredients": [ingredient_ids[0], ingredient_ids[1]]
        }
        with allure.step("Отправляем запрос на создание заказа"):         
            response = client.create_order({}, order_data["ingredients"])
            response_data = response.json()

        with allure.step("Проверяем статус ответа"):       
            assert response.status_code == 401
        with allure.step("Проверяем данные ответа"):
            assert response_data["success"] is False
            assert response_data["message"] == "You should be authorised"

    @allure.story("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self,created_user):
        client = StellarBurgersApiClient()

        tokens = created_user["registration_response"]
        headers = {"Authorization": f"{tokens['accessToken']}"}

        with allure.step("Отправляем запрос на создание заказа"):         
            response = client.create_order(headers, [])
            response_data = response.json()
        
        with allure.step("Проверяем статус ответа"):  
            assert response.status_code == 400
        with allure.step("Проверяем данные ответа"):
            assert response_data["success"] is False
            assert response_data["message"] == "Ingredient ids must be provided"

    @allure.story("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient(self,created_user):
        client = StellarBurgersApiClient()
        tokens = created_user["registration_response"]
        
        headers = {
            "Authorization": f"{tokens['accessToken']}"
        }
        invalid_ids = ["hash"]  # просто список
        response = client.create_order(headers, invalid_ids)
        with allure.step("Отправляем запрос на создание заказа"):         
            response = client.create_order(headers, invalid_ids)

        with allure.step("Проверяем статус ответа"):          
            assert response.status_code == 500