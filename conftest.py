import pytest
import requests
import os
from dotenv import load_dotenv

load_dotenv()

def pytest_addoption(parser):
    parser.addoption("--env", action="store", default="stage")

@pytest.fixture(scope="session")
def env_config(request):
    env = request.config.getoption("--env")
    return {
        "base_url": os.getenv('STAGE_URL'),
        "auth_url": os.getenv('AUTH_URL'),
        "user_service_url": os.getenv('USER_SERVICE_URL')
    }

@pytest.fixture(scope="session", autouse=True)
def token_generation(env_config):
    request_url = env_config["auth_url"]
    olympys_headers = {
        "X-CLIENT-ID": os.getenv("AUTH_CLIENT_ID"),
        "Content-Type": "application/json",
        "accept": "application/json"
    }
    request_payload = {
        "type": "PASSWORD",
        "username": os.getenv("AUTH_USER"),
        "password": os.getenv("AUTH_PASS"),
        "ttlInfo": {
            "ttlSeconds": 86400,
            "jwtTtlSeconds": 86400
        }
    }
    response = requests.post(url=request_url, headers=olympys_headers, json=request_payload)
    response_data = response.json()
    response_token = response_data.get("token")
    captured_token = f"O-Bearer {response_token}"
    return captured_token
        

@pytest.fixture(scope="function", autouse=True)
def fetch_userid(token_generation, env_config):
    request_url = f"{env_config["user_service_url"]}/v1/lookups/phone/7981387338"
    headers = {
        "Authorization": token_generation
    }
    response = requests.get(url=request_url, headers=headers)
    response_data = response.json()
    return response_data.get("userId")