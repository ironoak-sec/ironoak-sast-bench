from aws_cdk import Stack, aws_lambda as _lambda
from constructs import Construct


class HardcodedLambdaStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        _lambda.Function(
            self,
            "SyncWorker",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="worker.handler",
            code=_lambda.Code.from_asset("src/worker"),
            environment={
                "AWS_ACCESS_KEY_ID": "AKIAIOSFODNN7EXAMPLE",
                "API_TOKEN": "prod_sync_secret_token_a1b2c3d4e5f6g7h8",
                "DB_PASSWORD": "ProdSyncPassword!2026",
            },
        )
