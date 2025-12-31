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

@pytest.fixture(scope="function")
def push_notification_data(token_generation, fetch_userid):
    apibase = Apibase()
    base_url = ReadConfig.getBaseurl()
    url = f"{base_url}/v1/communication/send/push/unicast"
    my_device_id = device_id()
    (payload, request_id, message_id, grouping_key, sent_at, expires_at) = apibase.crm_kill_switch_payload(user_id_arg=fetch_userid,device_id_arg=device_id)
    headers = {
        "Authorization": token_generation,
        "Content-Type": "application/json",
        "host": "zencast.nixy.stg-drove.phonepe.nb6",
        "accept": "application/json"
    }
    response = requests.post(url=url, json=payload, headers=headers)
    assert response.status_code == 200
    return {
        "request_id": request_id,
        "message_id": message_id,
        "grouping_key": grouping_key,
        "sent_at": sent_at,
        "expires_at": expires_at,
        "device_id": my_device_id
    }
