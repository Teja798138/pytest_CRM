from Utilities.utils import device_id
import random
import time
from datetime import datetime, timedelta

class Apibase_text_pn:
    def __init__(self):
        self.generate_random_requestid = None
        self.generate_random_messageid = None
        self.generate_random_groupingkey = None
        self.one_day_ago_epoch = None
        self.current_epoch_milliseconds = None

    def _generate_runtime_values(self):
        self.generate_random_requestid = f"test-apr-14-1st{random.randint(10,50)}"
        self.generate_random_messageid = f"test-apr-14-1st-msg{random.randint(30,80)}"
        self.generate_random_groupingkey = f"test-apr-14-1s{random.randint(20,90)}"
        self.one_day_ago = datetime.now() - timedelta(days=1)
        self.one_day_ago_epoch = int(time.mktime(self.one_day_ago.timetuple()) * 1000)
        self.current_epoch_milliseconds = int((datetime.now() + timedelta(minutes=5)).timestamp() * 1000)


    ## ----------------- CRM TEXT PN PAYLOAD ---------------##
    def crm_text_pn_payload(self, userid_arg, device_arg):

        self._generate_runtime_values()

        payload = {
    "requestId": self.generate_random_requestid,
    "userId": userid_arg,
    "deviceId": device_arg,
    "profileId": "CONSUMER_PROMOTIONAL",
    "appMessage": {
        "version": 2,
        "messageId": self.generate_random_messageid,
        "groupingKey": self.generate_random_groupingkey,
        "source": {
            "type": "PHONEPE"
        },
        "data": {
            "syncSections": [
                {
                    "type": "all"
                }
            ],
            "placements": [
                {
                    "scope": "DRAWER",
                    "template": {
                        "templateId": "TITLE_MESSAGE_IMAGE",
                        "templateParams": {
                            "value": {
                                "title": "Shruthi-apr-14-1st",
                                "message": "test-apr-14-1st"
                            }
                        },
                        "nav": {
                            "key": "action_redirection",
                            "params": {
                                "action_nav": "prepaidMobile",
                                "redirection_data": {
                                    "type": "STATIC",
                                    "content": "{\"data\":[]}"
                                }
                            }
                        }
                    },
                    "deferment": {
                        "type": "NONE",
                        "minutes": 1
                    }
                }
            ],
            "campaignId": "testcampaign1",
            "communicationIntent": "PROMOTIONAL",
            "utm_source": "Push",
            "utm_medium": "Hawkeye",
            "utm_campaign": "testcampaign"
        },
        "properties": {
            "editable": True,
            "deletable": True,
            "override": True,
            "unsubscriptionSupported": False
        },
        "sentAt": self.one_day_ago_epoch,
        "expiresAt": self.current_epoch_milliseconds
    }
}
        return payload, self.generate_random_requestid, self.generate_random_messageid, self.generate_random_groupingkey, self.one_day_ago_epoch, self.current_epoch_milliseconds
      
    ## ----------------- CRM TEXT PN KILL SWITCH PAYLOAD ---------------##
    def crm_text_kill_switch_payload(self, request_id_arg, user_id_arg, device_id_arg, message_id_arg, grouping_key_arg, sent_at_arg, expires_at_arg):
        payload = {
        "requestId": request_id_arg,
        "entityId": user_id_arg,
        "deviceId": device_id_arg,
        "profileId": "CONSUMER_PROMOTIONAL",
        "appMessage": {
            "version": 2,
            "messageId": message_id_arg,
            "groupingKey": grouping_key_arg,
            "source": {
                "type": "PHONEPE"
            },
            "data": {
                "syncSections": [
                    {
                        "type": "crm_kill_switch",
                        "params": {
                            "createdAt": sent_at_arg,
                            "killSwitch": {
                                "mode": "PERPETUAL",
                                "killSwitchScope": {
                                    "campaignId": "testcampaign1",
                                    "scope": "CAMPAIGN"
                                }
                            }
                        }
                    }
                ],
                "placements": [],
                "campaignId": "testcampaign1",
                "communicationIntent": "PROMOTIONAL",
                "utm_source": "Push",
                "utm_medium": "Hawkeye",
                "utm_campaign": "testcampaign"
            },
            "properties": {
                "editable": True,
                "deletable": True,
                "override": True,
                "unsubscriptionSupported": False
            },
            "sentAt": sent_at_arg,
            "expiresAt": expires_at_arg
        }
    }
        return payload