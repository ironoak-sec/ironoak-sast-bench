from aws_cdk import Stack, aws_ecr as ecr, aws_kms as kms
from constructs import Construct


class ImmutableEcrStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "BackendImagesKey", enable_key_rotation=True)
        ecr.Repository(
            self,
            "BackendImages",
            image_scan_on_push=True,
            image_tag_mutability=ecr.TagMutability.IMMUTABLE,
            encryption=ecr.RepositoryEncryption.KMS,
            encryption_key=key,
        )
