from aws_cdk import Stack, aws_sns as sns
from constructs import Construct


class PlaintextNotifyTopicStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        sns.Topic(self, "BillingNotifications", enforce_ssl=False)
