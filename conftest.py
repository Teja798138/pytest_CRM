import pytest
import requests
from Utilities.utils import device_id
from Utilities.readproperties import ReadConfig

@pytest.fixture(scope="session", autouse=True)
def token_generation():
    request_url = "https://olympus-im-stage.phonepe.com/olympus/im/v1/auth/login"
    olympys_headers = {
        "X-CLIENT-ID": "olympusim",
        "Content-Type": "application/json",
        "accept": "application/json"
    }
    request_payload = {
        "type": "PASSWORD",
        "username": "voduri.quali.con@phonepe.com",
        "password": "Tejamech1@",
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
def fetch_userid(token_generation):
    request_url = "http://userservice.nixy.stg-drove.phonepe.nb6/v1/lookups/phone/7981387338"
    headers = {
        "Authorization": token_generation
    }
    response = requests.get(url=request_url, headers=headers)
    response_data = response.json()
    return response_data.get("userId")