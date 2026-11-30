from aws_cdk import Stack, aws_ec2 as ec2, aws_eks as eks
from constructs import Construct


class PublicK8sStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        eks.Cluster(
            self,
            "PlatformEks",
            vpc=vpc,
            version=eks.KubernetesVersion.V1_30,
            endpoint_access=eks.EndpointAccess.PUBLIC,
            cluster_logging=[],
        )
