from aws_cdk import Stack, aws_s3 as s3
from constructs import Construct


class PublicDataLakeStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        bucket = s3.Bucket(
            self,
            "AnalyticsBucket",
            public_read_access=True,
            block_public_access=s3.BlockPublicAccess.BLOCK_ACLS,
            enforce_ssl=False,
        )
        bucket.grant_public_access()
