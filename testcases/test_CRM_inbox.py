import pytest
from Apibase_inbox import Apibase_inbox
from Utilities.utils import device_id
import requests
from Utilities.readproperties import ReadConfig
import time

class Test_cases:
    @pytest.mark.sanity_inbox_notification
    def test_crm_inbox_notification(self, token_generation, fetch_userid):
            apibase = Apibase_inbox()
            payload, self.inbox_requestid, self.inbox_messageid, self.inbox_groupingkey, self.one_day_ago_epoch, self.current_epoch_milliseconds = apibase.crm_inbox_payload(
                    userid_arg=fetch_userid,
                    device_arg=device_id()
                )
            base_url = ReadConfig.getBaseurl()
            url = f"{base_url}/v1/communication/send/pubSub/unicast"
            headers = {
                "Authorization": token_generation,
                "Content-Type": "application/json",
                "host": "zencast.nixy.stg-drove.phonepe.nb6",
                "accept": "application/json"
            }
            response = requests.post(url=url, json=payload, headers=headers)
            print(response.json())
            assert response.status_code == 200, f"Inbox Notification API failed. Status: {response.status_code}"
            print("\nInbox notification successfully executed. Inbox message should now be visible.")

            time.sleep(5)  # Wait for 5 seconds before triggering the kill switch

            kill_payload = apibase.crm_inbox_kill_switch_payload(
                request_id_arg= self.inbox_requestid,
                user_id_arg=fetch_userid,
                device_id_arg = device_id(),
                message_id_arg=self.inbox_messageid,
                grouping_key_arg=self.inbox_groupingkey,
                sent_at_arg=self.one_day_ago_epoch,
                expires_at_arg=self.current_epoch_milliseconds
            )
            base_url = ReadConfig.getBaseurl()
            url = f"{base_url}/v1/communication/send/pubSub/unicast"
            headers = {
                "Authorization": token_generation,
                "Content-Type": "application/json",
                "host": "zencast.nixy.stg-drove.phonepe.nb6",
                "accept": "application/json"
            }
            response = requests.post(url=url, json=kill_payload, headers=headers)
            print(response.json())
            assert response.status_code == 200, f"Inbox Notification Kill Switch API failed. Status: {response.status_code}"
            print("\nInbox Notification Kill Switch successfully executed. Inbox message should not be visible.")  
            