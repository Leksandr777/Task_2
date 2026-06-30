import pytest
import requests
#import allure
from helpers import create_user
from helpers import get_ingredients
import random

BASE_URL = "https://stellarburgers.education-services.ru/api/orders"


class TestGetUserOrders:

    def test_get_user_order_with_auth(self,created_user):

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
        
        
        response_create = requests.post(BASE_URL, json=order_data, headers=headers)
        create_response_data = response_create.json()  
        order_number = create_response_data["order"]["number"]
        

        response_get = requests.get(BASE_URL, headers=headers)
        get_response_data = response_get.json()
 #       with allure.step("Проверяем статус ответа"):
        assert response_get.status_code == 200

 #       with allure.step("Проверяем наличие созданного заказа"):
        assert get_response_data["success"] is True
        assert len(get_response_data["orders"]) >= 1


        for order in get_response_data["orders"]:
            if order["number"] == order_number:
                assert "ingredients" in order
                assert "_id" in order
                assert "status" in order
                assert "number" in order
                assert "createdAt" in order
                assert "updatedAt" in order

#    @allure.story("Попытка получения заказов неавторизованным пользователем")
    def test_get_user_orders_without_auth(self):
        response = requests.get(BASE_URL)
        response_data = response.json()
        
        assert response.status_code == 401
        assert response_data["success"] is False
        assert response_data["message"] == "You should be authorised"