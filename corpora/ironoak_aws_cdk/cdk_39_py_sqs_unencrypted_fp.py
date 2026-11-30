from aws_cdk import Stack, aws_kms as kms, aws_sqs as sqs
from constructs import Construct


class EncryptedJobsQueueStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "JobsQueueKey", enable_key_rotation=True)
        sqs.Queue(
            self,
            "JobsQueue",
            encryption=sqs.QueueEncryption.KMS,
            encryption_master_key=key,
            enforce_ssl=True,
        )
