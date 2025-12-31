from Utilities.utils import device_id
import random
import time
from datetime import datetime, timedelta


class Apibase_inbox:
    def __init__(self):
        self.inbox_requestid = None
        self.inbox_messageid = None
        self.inbox_groupingkey = None
        self.one_day_ago_epoch = None
        self.current_epoch_milliseconds = None

    def _generate_runtime_values(self):
        self.inbox_requestid = f"reqShru{random.randint(1000,9999)}"
        self.inbox_messageid = f"msgShru{random.randint(1000,9999)}"
        self.inbox_groupingkey = f"groupShru{random.randint(1000,9999)}"
        self.one_day_ago = datetime.now() - timedelta(days=1)
        self.one_day_ago_epoch = int(time.mktime(self.one_day_ago.timetuple()) * 1000)
        self.current_epoch_milliseconds = int((datetime.now() + timedelta(minutes=5)).timestamp() * 1000)

    ## ----------------- CRM INBOX PAYLOAD ---------------##

    def crm_inbox_payload(self, userid_arg, device_arg):
        self._generate_runtime_values()
        crm_inbox_payload = {
        "requestId": self.inbox_requestid,
        "profileId": "CONSUMER_TRANSACTIONAL",
        "enableRetry": False,
        "entityId": userid_arg,
        "deviceId": device_arg,
        "customTags": {
            "tag1": "karthik-test-campa631",
            "tag2": "1",
            "tag3": userid_arg,
            "tag4": "HE@CM22041319515587550137252@1@d675e16c-8285-455a-8649-1046d3098c50",
            "tag5": ""
        },
        "appMessage": {
            "messageId": self.inbox_messageid,
            "groupingKey": self.inbox_groupingkey,
            "source": {
                "type": "PHONEPE"
            },
            "data": {
                "placements": [
                    {
                        "scope": "INBOX",
                        "expiresAt": self.one_day_ago_epoch,
                        "template": {
                            "templateId": "ICON_TITLE_SUBTITLE",
                            "templateParams": {
                                "value": {
                                    "title": "myinboxstagetest",
                                    "subTitle": "Click here",
                                    "iconURL": "https:October was a memorable month for us. We hit the 250 million user mark in India."
                                }
                            },
                            "nav": {
                                "key": "action_redirection",
                                "params": {
                                    "deepLinkIOS": "phonepestage://dg?providerId=SAFEGOLD"
                                }
                            }
                        },
                        "deferment": {
                            "type": "NONE",
                            "minutes": 1,
                            "future": self.current_epoch_milliseconds,
                            "retryWindowInSec": 0
                        }
                    },
                    {
                        "scope": "DRAWER",
                        "expiresAt": self.current_epoch_milliseconds,
                        "template": {
                            "templateId": "TITLE_MESSAGE_IMAGE",
                            "templateParams": {
                                "value": {
                                    "title": "Shrudrawernotif",
                                    "message": "Click here",
                                    "image": "https://hexcode.in/wp-content/uploads/phonepe-refer-earn-offer.jpg"
                                }
                            },
                            "nav": {
                                "key": "action_redirection",
                                "params": {
                                    "deepLinkIOS": "phonepestage://dg?providerId=SAFEGOLD"
                                }
                            }
                        },
                        "deferment": {
                            "type": "NONE",
                            "minutes": 1,
                            "future": self.current_epoch_milliseconds,
                            "retryWindowInSec": 0
                        }
                    }
                ],
                "campaignId": "karthik-test-campa631",
                "communicationIntent": "TRANSACTIONAL",
                "syncSections": [
                    {
                        "type": "all",
                        "params": {
                            "testKey1": "testValue1",
                            "testKey2": "testValue2"
                        }
                    }
                ],
                "utm_source": "Push",
                "utm_medium": "Hawkeye",
                "utm_campaign": "HAWKEYE@OWRkYmRmMmNiYzdhZThiMWZmYjNkNmNjMDg3Y2Q1MTA3OTNlNjczOTM3MzdjMGQ2MGJlYjM3MDZmMTUxMGQ4MThlOGQ3NzJjM2EwZjRhYTI0NTk5NGQ1ZGQ0YzcxM2VjNTkwN2IzMjRmOWIzYjM0YjFlOGVlMjMxMDliYTNmNGE3Y2RlOWI4NTgzYWU2Zjc5MDU5ZjZkNDY2NThiYTNjOGY3MmUyNTE1Zjk4YmJmNWU6ZTNjMzZlMzQ5YWFkYzZhOWUwMTA2ZTkxODJhNTE0NjY"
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
        return crm_inbox_payload, self.inbox_requestid, self.inbox_messageid, self.inbox_groupingkey, self.one_day_ago_epoch, self.current_epoch_milliseconds


    def crm_inbox_kill_switch_payload(self, request_id_arg, user_id_arg, device_id_arg, message_id_arg, grouping_key_arg, sent_at_arg, expires_at_arg):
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