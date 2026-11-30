from aws_cdk import Stack, aws_cloudtrail as cloudtrail, aws_kms as kms
from constructs import Construct


class StrongTrailStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "AccountTrailKey", enable_key_rotation=True)
        cloudtrail.Trail(
            self,
            "AccountTrail",
            enable_file_validation=True,
            is_multi_region_trail=True,
            encryption_key=key,
        )
