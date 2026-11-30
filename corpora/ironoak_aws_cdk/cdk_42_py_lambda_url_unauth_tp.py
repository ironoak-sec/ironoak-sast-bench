from aws_cdk import Stack, aws_lambda as _lambda
from constructs import Construct


class PublicLambdaUrlStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        fn.add_function_url(
            auth_type=_lambda.FunctionUrlAuthType.NONE,
            cors=_lambda.FunctionUrlCorsOptions(allowed_origins=["*"]),
        )
