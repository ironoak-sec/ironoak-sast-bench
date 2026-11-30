from aws_cdk import Stack, aws_ecs as ecs
from constructs import Construct


class PrivilegedWorkerStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        td = ecs.Ec2TaskDefinition(self, "WorkerTask")
        td.add_container(
            "Worker",
            image=ecs.ContainerImage.from_registry("acme/worker:latest"),
            memory_limit_mib=512,
            privileged=True,
            readonly_root_filesystem=False,
            user="root",
        )
