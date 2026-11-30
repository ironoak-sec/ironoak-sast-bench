from aws_cdk import Duration, Stack, aws_ec2 as ec2, aws_rds as rds
from constructs import Construct


class PrivateRdsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.DatabaseInstance(
            self,
            "CustomerDb",
            engine=rds.DatabaseInstanceEngine.mysql(version=rds.MysqlEngineVersion.VER_8_0),
            vpc=vpc,
            vpc_subnets=ec2.SubnetSelection(subnet_type=ec2.SubnetType.PRIVATE_ISOLATED),
            publicly_accessible=False,
            storage_encrypted=True,
            deletion_protection=True,
            multi_az=True,
            backup_retention=Duration.days(14),
            credentials=rds.Credentials.from_generated_secret("admin"),
        )
