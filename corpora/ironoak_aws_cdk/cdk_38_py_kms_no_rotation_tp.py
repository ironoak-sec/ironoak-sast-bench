from aws_cdk import RemovalPolicy, Stack, aws_kms as kms
from constructs import Construct


class StaticKmsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        kms.Key(
            self,
            "TokenSigningKey",
            enable_key_rotation=False,
            removal_policy=RemovalPolicy.DESTROY,
        )
