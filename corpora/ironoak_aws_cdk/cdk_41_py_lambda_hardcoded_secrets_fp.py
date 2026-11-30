from aws_cdk import Stack, aws_lambda as _lambda, aws_secretsmanager as secretsmanager
from constructs import Construct


class SecretRefLambdaStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        secret = secretsmanager.Secret(self, "SyncWorkerSecret")
        fn = _lambda.Function(
            self,
            "SyncWorker",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="worker.handler",
            code=_lambda.Code.from_asset("src/worker"),
            environment={"SECRET_ARN": secret.secret_arn},
        )
        secret.grant_read(fn)
