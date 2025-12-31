import pytest
from Apibase_pn import Apibase_pn
from Utilities.utils import device_id
import requests
from Utilities.readproperties import ReadConfig
import time

class Test_cases:
    @pytest.mark.sanity_pn_notification_with_cta
    def test_crm_pn_notification(self, token_generation, fetch_userid):
            apibase = Apibase_pn()
            payload, self.request_id, self.message_id, self.grouping_key, self.sent_at, self.expires_at = apibase.crm_pn_cta_payload(
                 userid_arg=fetch_userid,
                device_arg=device_id()
            )
            base_url = ReadConfig.getBaseurl()
            url = f"{base_url}/v1/communication/send/push/unicast"
            headers = {
                "Authorization": token_generation,
                "Content-Type": "application/json",
                "host": "zencast.nixy.stg-drove.phonepe.nb6",
                "accept": "application/json"
            }
            response = requests.post(url=url, json=payload, headers=headers)
            print(response.json())
            assert response.status_code == 200, f"Push Notification API failed. Status: {response.status_code}"
            print("\nPush notification successfully executed. PN should now be visible.")

            time.sleep(5)  # Wait for 5 seconds before triggering the kill switch

            kill_payload = Apibase_pn.crm_kill_switch_payload(
                request_id_arg= self.request_id,
                user_id_arg=fetch_userid,
                device_id_arg = device_id(),
                message_id_arg=self.message_id,
                grouping_key_arg=self.grouping_key,
                sent_at_arg=self.sent_at,
                expires_at_arg=self.expires_at
            )
            base_url = ReadConfig.getBaseurl()
            url = f"{base_url}/v1/communication/send/push/unicast"
            headers = {
                "Authorization": token_generation,
                "Content-Type": "application/json",
                "host": "zencast.nixy.stg-drove.phonepe.nb6",
                "accept": "application/json"
            }
            response = requests.post(url=url, json=kill_payload, headers=headers)
            print(response.json())
            assert response.status_code == 200, f"Push Notification Kill Switch API failed. Status: {response.status_code}"
            print("\nPush Notification Kill Switch successfully executed. PN should not be visible.")