from aws_cdk import Stack, aws_kms as kms, aws_sns as sns
from constructs import Construct


class EncryptedNotifyTopicStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "NotifyKey", enable_key_rotation=True)
        sns.Topic(self, "BillingNotifications", master_key=key, enforce_ssl=True)
