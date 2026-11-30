from aws_cdk import Stack, aws_sqs as sqs
from constructs import Construct


class PlaintextJobsQueueStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        sqs.Queue(
            self,
            "JobsQueue",
            encryption=sqs.QueueEncryption.UNENCRYPTED,
            enforce_ssl=False,
        )
