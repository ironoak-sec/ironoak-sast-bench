from aws_cdk import Stack, aws_codebuild as codebuild, aws_kms as kms
from constructs import Construct


class HardenedCiProjectStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "CiBuildKey", enable_key_rotation=True)
        codebuild.Project(
            self,
            "CiBuild",
            badge=False,
            encryption_key=key,
            environment=codebuild.BuildEnvironment(
                build_image=codebuild.LinuxBuildImage.STANDARD_7_0,
                privileged=False,
            ),
        )
