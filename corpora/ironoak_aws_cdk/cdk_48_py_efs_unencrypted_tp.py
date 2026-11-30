from aws_cdk import Stack, aws_ec2 as ec2, aws_efs as efs
from constructs import Construct


class PlaintextEfsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        efs.FileSystem(self, "MediaVolume", vpc=vpc, encrypted=False, enable_automatic_backups=False)
