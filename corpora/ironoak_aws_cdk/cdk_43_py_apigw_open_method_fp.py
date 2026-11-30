from aws_cdk import Stack, aws_apigateway as apigw, aws_lambda as _lambda
from constructs import Construct


class SecuredApiStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        api = apigw.RestApi(
            self,
            "PaymentsApi",
            deploy_options=apigw.StageOptions(
                logging_level=apigw.MethodLoggingLevel.INFO,
                tracing_enabled=True,
            ),
        )
        refunds = api.root.add_resource("refunds")
        refunds.add_method(
            "POST",
            apigw.LambdaIntegration(fn),
            authorization_type=apigw.AuthorizationType.IAM,
            api_key_required=True,
        )
