from aws_cdk import Stack, aws_cloudfront as cf, aws_cloudfront_origins as origins, aws_s3 as s3
from constructs import Construct


class CleartextCdnStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, bucket: s3.IBucket, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        cf.Distribution(
            self,
            "DocsCdn",
            default_behavior=cf.BehaviorOptions(
                origin=origins.S3Origin(bucket),
                viewer_protocol_policy=cf.ViewerProtocolPolicy.ALLOW_ALL,
            ),
            minimum_protocol_version=cf.SecurityPolicyProtocol.TLS_V1,
        )
