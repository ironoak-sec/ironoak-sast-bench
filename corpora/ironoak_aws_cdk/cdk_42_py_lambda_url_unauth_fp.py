from aws_cdk import Stack, aws_lambda as _lambda
from constructs import Construct


class IamLambdaUrlStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        fn.add_function_url(
            auth_type=_lambda.FunctionUrlAuthType.AWS_IAM,
            cors=_lambda.FunctionUrlCorsOptions(allowed_origins=["https://console.example.com"]),
        )
