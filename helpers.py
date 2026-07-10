import requests
import random

def generate_user_data():
    suffix = random.randint(1, 10000)
    return {
        "email": f"test_user_{suffix}@test.ru",
        "password": "TestPassword123!",
        "name": f"TestName_{suffix}"
    }

