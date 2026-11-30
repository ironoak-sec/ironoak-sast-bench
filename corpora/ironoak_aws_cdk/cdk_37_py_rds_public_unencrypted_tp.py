from aws_cdk import Duration, SecretValue, Stack, aws_ec2 as ec2, aws_rds as rds
from constructs import Construct


class PublicRdsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.DatabaseInstance(
            self,
            "CustomerDb",
            engine=rds.DatabaseInstanceEngine.mysql(version=rds.MysqlEngineVersion.VER_8_0),
            vpc=vpc,
            publicly_accessible=True,
            storage_encrypted=False,
            deletion_protection=False,
            backup_retention=Duration.days(0),
            credentials=rds.Credentials.from_password("admin", SecretValue.unsafe_plain_text("HardcodedRds!2026")),
        )
