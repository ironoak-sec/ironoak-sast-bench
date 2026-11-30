from aws_cdk import Stack, aws_ecr as ecr
from constructs import Construct


class MutableEcrStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        ecr.Repository(
            self,
            "BackendImages",
            image_scan_on_push=False,
            image_tag_mutability=ecr.TagMutability.MUTABLE,
        )
