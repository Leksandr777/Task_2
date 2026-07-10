import pytest
from api_client import StellarBurgersApiClient
from helpers import generate_user_data

@pytest.fixture
def created_user():
    client = StellarBurgersApiClient()
    user_data = generate_user_data()
    
    response = client.create_user(user_data)
    reg_data = response.json()
    
    yield {
        "user_data": user_data,
        "registration_response": reg_data
    }
    
    if "accessToken" in reg_data:
        headers = {"Authorization": f"{reg_data['accessToken']}"}
        client.delete_user(headers)