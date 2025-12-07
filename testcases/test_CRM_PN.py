import pytest
from Apibase import Apibase
from Utilities.utils import device_id
import requests

class Test_cases(Apibase):
    @pytest.mark.sanity_crm_pn
    def test_crm_pn(self, token_generation, fetch_userid):
        try:
            url = "http://zencast.nixy.stg-drove.phonepe.nb6/v1/communication/send/push/unicast"
            my_device_id = device_id()
            payload = self.crm_pn_cta_payload(
                userid_arg = fetch_userid,
                device_arg = my_device_id
            )
            headers = {
                "Authorization": token_generation,
                "Content-Type": "application/json",
                "host": "zencast.nixy.stg-drove.phonepe.nb6"
            }
            response = requests.post(url=url, json=payload, headers=headers)
        except Exception as e:
            print(f"An error occurred: {e}")
        response_data = response.json()
        assert response.status_code == 200

    @pytest.mark.sanity_crm_pn
    def test_crm_text_pn(self, token_generation, fetch_userid):
        try:
            url = "http://zencast.nixy.stg-drove.phonepe.nb6/v1/communication/send/push/unicast"
            my_device_id = device_id()
            payload = self.crm_text_pn_payload(
                userid_arg = fetch_userid,
                device_arg = my_device_id
            )
            headers = {
                "Authorization": token_generation,
                "Content-Type": "application/json",
                "host": "zencast.nixy.stg-drove.phonepe.nb6"
            }
            response = requests.post(url=url, json=payload, headers=headers)
        except Exception as e:
            print(f"An error occurred: {e}")
        response_data = response.json()
        assert response.status_code == 200

    @pytest.mark.sanity_crm_pn
    def test_inbox_notification(self, token_generation, fetch_userid):
        try:
            url = "http://zencast.nixy.stg-drove.phonepe.nb6/v1/communication/send/pubSub/unicast"
            my_device_id = device_id()
            payload = self.crm_inbox_notification_payload(
                userid_arg = fetch_userid,
                device_arg = my_device_id
            )
            headers = {
                "Authorization": token_generation,
                "Content-Type": "application/json",
                "host": "zencast.nixy.stg-drove.phonepe.nb6"
            }
            response = requests.post(url=url, json=payload, headers=headers)
        except Exception as e:
            print(f"An error occured: {e}")
        response_data = response.json()
        assert response.status_code == 200