# api_client.py
import requests

class StellarBurgersApiClient:
    def __init__(self):
        base_url = "https://stellarburgers.education-services.ru"
        
        self.register_url = f"{base_url}/api/auth/register"
        self.login_url = f"{base_url}/api/auth/login"
        self.ingredients_url = f"{base_url}/api/ingredients"
        self.orders_url = f"{base_url}/api/orders"
        self.delete_user_url = f"{base_url}/api/auth/user"
        self.user_url = f"{base_url}/api/auth/user"

    def create_user(self, payload: dict):
        response = requests.post(self.register_url, json=payload)
        return response

    def get_ingredients(self):
        response = requests.get(self.ingredients_url)
        return response

    def create_order(self, headers: dict, ingredients_ids: list):
        payload = {"ingredients": ingredients_ids}
        response = requests.post(self.orders_url, json=payload, headers=headers)
        return response

    def get_orders(self, headers: dict):
        response = requests.get(self.orders_url, headers=headers)
        return response

    def delete_user(self, headers: dict):
        response = requests.delete(self.delete_user_url, headers=headers)
        return response
    
    def login_user(self, payload: dict):
        return requests.post(self.login_url, json=payload)
    
    def update_user(self, headers: dict, payload: dict):
        return requests.patch(self.user_url, json=payload, headers=headers)