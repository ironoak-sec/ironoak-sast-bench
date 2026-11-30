from aws_cdk import Stack, aws_iam as iam
from constructs import Construct


class RestrictedTrustRoleStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        iam.Role(
            self,
            "PartnerRole",
            assumed_by=iam.AccountPrincipal("444455556666").with_conditions(
                {"StringEquals": {"sts:ExternalId": "partner-sync-id"}}
            ),
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name("ReadOnlyAccess"),
            ],
        )
