from Utilities.utils import device_id
import random
import time
from datetime import datetime, timedelta


class Apibase:
    one_day_ago = datetime.now() - timedelta(days=1)
    one_day_ago_epoch = int(time.mktime(one_day_ago.timetuple()) * 1000)
    current_epoch_milliseconds = int((datetime.now() + timedelta(minutes=5)).timestamp() * 1000)


    def crm_pn_cta_payload(self, userid_arg, device_arg):
        
        generate_random_requestid = f"Requeestb{random.randint(10,50)}cbcbeg"
        generate_messageid = f"Requeestb{random.randint(10,50)}cbdf19"
        generate_groupingkey = f"Requeestb{random.randint(10,50)}cdfb49" 

        payload = {
            "requestId": generate_random_requestid,
    "entityId": userid_arg,
    "deviceId": device_arg,
    "profileId": "CONSUMER_PROMOTIONAL",
    "appMessage": {
        "messageId": generate_messageid,
        "groupingKey": generate_groupingkey,
        "source": {
            "type": "PHONEPE"
        },
        "data": {
            "placements": [
                {
                    "scope": "DRAWER",
                    "template": {
                        "category":"REMIND_USER_TO_USER_RECEIVED_REQUEST",
                        "templateId": "TITLE_MESSAGE_IMAGE",
                        "templateParams": {
                            "value": {
                                "image": "https://imgstatic.phonepe.com/images/notifications/900/480/notification-15-04-22-health999.png",
                                "title": "Karan's Travel Garage",
                                "message": "Starting at just ₹998*. Secure yourself against rising medical costs right away!",
                                "headerSubText": "HeaderSubText",
                                "largeIconUrl": "https://imgstatic.phonepe.com/images/notifications/900/480/notification-15-04-22-health999.png",
                                "fontColor": "red",
                                "bgColor": "#f00000"
                            }
                        },
                        "nav": {
                            "key": "action_redirection",
                            "params": {
                                "deepLinkIOS": "phonepe://sachetInsurance?category=HEALTH_INSURANCE&product=SIMPLE_HEALTH",
                                "action_nav": "sachetInsuranceHome",
                                "redirection_data": {
                                    "data": [
                                        {
                                            "key": "category",
                                            "value": "HEALTH_INSURANCE",
                                            "isEncoded": False
                                        },
                                        {
                                            "key": "productType",
                                            "value": "SIMPLE_HEALTH",
                                            "isEncoded": False
                                        }
                                    ]
                                }
                            },
                            "callToAction": []
                        }
                    },
                    "fallbackStrategy": "NONE",
                    "deferment": {
                        "type": "NONE"
                    },
                    "expiresAt": self.current_epoch_milliseconds,
                    "nav": {
                        "key": "action_redirection",
                        "params": {
                            "deepLinkIOS": "phonepe://sachetInsurance?category=HEALTH_INSURANCE&product=SIMPLE_HEALTH",
                            "action_nav": "sachetInsuranceHome",
                            "redirection_data": {
                                "data": [
                                    {
                                        "key": "category",
                                        "value": "HEALTH_INSURANCE",
                                        "isEncoded": False
                                    },
                                    {
                                        "key": "productType",
                                        "value": "SIMPLE_HEALTH",
                                        "isEncoded": False
                                    }
                                ]
                            }
                        },
                        "callToAction": []
                    }
                }
            ],
            "campaignId": "karthik_campaign_Feb27_02",
            "syncSections": [],
            "communicationIntent": "PROMOTIONAL",
            "utm_source": "Push",
            "utm_medium": "Hawkeye",
            "utm_campaign": "karthik_campaign_Feb27_02"
        },
        "properties": {
            "editable": True,
            "deletable": True,
            "override": True,
            "unsubscriptionSupported": False
        },
        "customParams": {
            "customTag2": "1",
            "customTag1": "karthik_campaign_Feb27_02",
            "customTag4": "karthik_campaign_Feb27_02",
            "customTag3": userid_arg,
            "customTag5": ""
        },
        "sentAt": self.one_day_ago_epoch,
        "expiresAt": self.current_epoch_milliseconds,
        "version": 2,
        "destination": {
            "mailboxName": "CONSUMER_U2407052254592936935069@zencast",
            "type": "USER_RESTRICTED"
        }
    }
        }
        return payload
    
## ----------------- CRM TEXT PN PAYLOAD ---------------##
    def crm_text_pn_payload(self, userid_arg, device_arg):
        generate_random_requestid = f"test-apr-14-1st{random.randint(10,50)}"
        generate_random_messageid = f"test-apr-14-1st-msg{random.randint(30,80)}"
        generate_random_groupingkey = f"test-apr-14-1s{random.randint(20,90)}"

        payload = {
    "requestId": generate_random_requestid,
    "userId": userid_arg,
    "deviceId": device_arg,
    "profileId": "CONSUMER_PROMOTIONAL",
    "appMessage": {
        "version": 2,
        "messageId": generate_random_messageid,
        "groupingKey": generate_random_groupingkey,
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
        return payload
      
## ----------------- INBOX NOTIFICATION PAYLOAD ---------------##
    def crm_inbox_notification_payload(self, userid_arg, device_arg):
        generate_random_requestid = f"reqShrul{random.randint(101,380)}"
        generate_random_messageid = f"msgShru1{random.randint(201,480)}"
        generate_random_groupingkey = f"msgShru1{random.randint(301,680)}"
        
        payload = {
    "requestId": generate_random_requestid,
    "profileId": "CONSUMER_TRANSACTIONAL",
    "enableRetry": False,
    "entityId": userid_arg,
    "deviceId": device_arg,
    "customTags": {
        "tag1": "karthik-test-campa631",
        "tag2": "1",
        "tag3": device_arg,
        "tag4": "HE@CM22041319515587550137252@1@d675e16c-8285-455a-8649-1046d3098c50",
        "tag5": ""
    },
    "appMessage": {
        "messageId": generate_random_messageid,
        "groupingKey": generate_random_groupingkey,
        "source": {
            "type": "PHONEPE"
        },
        "data": {
            "placements": [
                {
                    "scope": "INBOX",
                    "expiresAt": self.current_epoch_milliseconds,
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
        return payload