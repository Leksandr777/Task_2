import requests
import random

BASE_REGISTER_URL = "https://stellarburgers.education-services.ru/api/auth/register"
BASE_INGREDIENTS_URL = "https://stellarburgers.education-services.ru/api/ingredients"
BASE_DELETE_URL = "https://stellarburgers.education-services.ru/api/auth/user"

def create_user():
    suffix = random.randint(1, 10000)
    user_data = {
        "email": f"test_user_{suffix}@test.ru",
        "password": "TestPassword123!",
        "name": f"TestName_{suffix}"
    }
    
    response = requests.post(BASE_REGISTER_URL, json=user_data)
    response_data = response.json()
    
    return {
        "user_data": user_data,
        "registration_response": response_data
    }

def get_ingredients():
    response = requests.get(BASE_INGREDIENTS_URL)
    return response.json()["data"]

def delete_user(user_info):

    tokens = user_info["registration_response"]
    
    headers = {
        "Authorization": f"{tokens['accessToken']}"
    }
    
    response = requests.delete(BASE_DELETE_URL, headers=headers)
    return response.status_code == 204