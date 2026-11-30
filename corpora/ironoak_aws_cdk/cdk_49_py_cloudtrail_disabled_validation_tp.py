from aws_cdk import Stack, aws_cloudtrail as cloudtrail
from constructs import Construct


class WeakTrailStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        cloudtrail.Trail(
            self,
            "AccountTrail",
            enable_file_validation=False,
            is_multi_region_trail=False,
        )
