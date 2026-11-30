from aws_cdk import Stack, aws_apigateway as apigw, aws_lambda as _lambda
from constructs import Construct


class OpenApiStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        api = apigw.RestApi(self, "PaymentsApi")
        refunds = api.root.add_resource("refunds")
        refunds.add_method(
            "POST",
            apigw.LambdaIntegration(fn),
            authorization_type=apigw.AuthorizationType.NONE,
        )
