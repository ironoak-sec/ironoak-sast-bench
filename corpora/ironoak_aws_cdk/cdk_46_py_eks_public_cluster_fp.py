from aws_cdk import Stack, aws_ec2 as ec2, aws_eks as eks, aws_kms as kms
from constructs import Construct


class PrivateK8sStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "K8sSecretsKey", enable_key_rotation=True)
        eks.Cluster(
            self,
            "PlatformEks",
            vpc=vpc,
            version=eks.KubernetesVersion.V1_30,
            endpoint_access=eks.EndpointAccess.PRIVATE,
            secrets_encryption_key=key,
            cluster_logging=[eks.ClusterLoggingTypes.API, eks.ClusterLoggingTypes.AUDIT],
        )
