from aws_cdk import Stack, aws_ec2 as ec2, aws_efs as efs, aws_kms as kms
from constructs import Construct


class EncryptedEfsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "MediaVolumeKey", enable_key_rotation=True)
        efs.FileSystem(
            self,
            "MediaVolume",
            vpc=vpc,
            encrypted=True,
            kms_key=key,
            enable_automatic_backups=True,
        )
