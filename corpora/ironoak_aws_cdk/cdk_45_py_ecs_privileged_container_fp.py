from aws_cdk import Stack, aws_ecs as ecs
from constructs import Construct


class HardenedWorkerStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        td = ecs.FargateTaskDefinition(self, "WorkerTask", cpu=512, memory_limit_mib=1024)
        td.add_container(
            "Worker",
            image=ecs.ContainerImage.from_registry("acme/worker:3.1.0"),
            readonly_root_filesystem=True,
            user="10001:10001",
            logging=ecs.LogDrivers.aws_logs(stream_prefix="worker"),
        )
