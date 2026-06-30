import pytest
import requests
from helpers import create_user, delete_user

@pytest.fixture
def created_user():
    user_info = create_user()
    yield user_info
    delete_user(user_info)