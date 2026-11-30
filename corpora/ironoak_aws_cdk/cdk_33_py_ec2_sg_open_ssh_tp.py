from aws_cdk import Stack, aws_ec2 as ec2
from constructs import Construct


class OpenAdminSgStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        sg = ec2.SecurityGroup(self, "AdminSg", vpc=vpc)
        sg.add_ingress_rule(ec2.Peer.any_ipv4(), ec2.Port.tcp(22), "Open SSH")
