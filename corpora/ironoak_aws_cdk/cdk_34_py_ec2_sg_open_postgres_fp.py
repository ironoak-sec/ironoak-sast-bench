from aws_cdk import Stack, aws_ec2 as ec2
from constructs import Construct


class InternalPostgresSgStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        vpc: ec2.IVpc,
        app_sg: ec2.ISecurityGroup,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)
        db_sg = ec2.SecurityGroup(self, "DbSg", vpc=vpc, allow_all_outbound=False)
        db_sg.add_ingress_rule(app_sg, ec2.Port.tcp(5432), "App tier only")
