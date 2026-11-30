from aws_cdk import Stack, aws_codebuild as codebuild
from constructs import Construct


class InsecureCiProjectStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        codebuild.Project(
            self,
            "CiBuild",
            badge=True,
            environment=codebuild.BuildEnvironment(
                build_image=codebuild.LinuxBuildImage.STANDARD_7_0,
                privileged=True,
            ),
        )
