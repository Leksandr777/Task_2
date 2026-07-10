
import pytest
import allure
from api_client import StellarBurgersApiClient



class TestGetUserOrders:

    def test_get_user_order_with_auth(self,created_user):

        client = StellarBurgersApiClient()
        tokens = created_user["registration_response"]
        
 
        ingredients_response = client.get_ingredients()
        ingredients = ingredients_response.json()["data"]
        ingredient_ids = [ingredient["_id"] for ingredient in ingredients]
               

        headers = {
            "Authorization": f"{tokens['accessToken']}"
        }
        order_ingredient_ids = [ingredient_ids[0], ingredient_ids[1]]
        
        with allure.step("Отправляем запрос на создание заказа"):         
            response_create = client.create_order(headers, order_ingredient_ids)
            create_response_data = response_create.json()  
            order_number = create_response_data["order"]["number"]
        
        with allure.step("Отправляем запрос на получение информации о заказе"):         
            response_get = client.get_orders(headers)
            get_response_data = response_get.json()

        get_response_data = response_get.json()
        with allure.step("Проверяем статус ответа"):
           assert response_get.status_code == 200

        with allure.step("Проверяем наличие созданного заказа"):
            assert get_response_data["success"] is True
            assert len(get_response_data["orders"]) >= 1


        with allure.step(f"Проверяем, что в ленте есть заказ №{order_number}"):
            order_numbers = [order["number"] for order in get_response_data["orders"]]
            assert order_number in order_numbers

    @allure.story("Попытка получения заказов неавторизованным пользователем")
    def test_get_user_orders_without_auth(self):
        client = StellarBurgersApiClient()
        with allure.step("Отправляем запрос на создание заказа"): 
            response = client.get_orders({})
            response_data = response.json()
        with allure.step("Проверяем данные в ответе"):       
            assert response.status_code == 401
            assert response_data["success"] is False
            assert response_data["message"] == "You should be authorised"