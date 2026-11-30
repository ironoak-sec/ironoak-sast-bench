from aws_cdk import Stack, aws_iam as iam
from constructs import Construct


class ScopedLambdaRoleStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, queue_arn: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        role = iam.Role(
            self,
            "IngestRole",
            assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
        )
        role.add_to_policy(
            iam.PolicyStatement(
                effect=iam.Effect.ALLOW,
                actions=["sqs:SendMessage"],
                resources=[queue_arn],
            )
        )
