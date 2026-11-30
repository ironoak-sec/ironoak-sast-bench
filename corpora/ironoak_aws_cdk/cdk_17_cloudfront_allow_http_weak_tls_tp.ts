import * as cdk from 'aws-cdk-lib';
import * as cloudfront from 'aws-cdk-lib/aws-cloudfront';
import * as origins from 'aws-cdk-lib/aws-cloudfront-origins';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class InsecureCdnStack extends cdk.Stack {
  constructor(scope: Construct, id: string, bucket: s3.IBucket) {
    super(scope, id);
    new cloudfront.Distribution(this, 'PortalDistribution', {
      defaultBehavior: {
        origin: new origins.S3Origin(bucket),
        viewerProtocolPolicy: cloudfront.ViewerProtocolPolicy.ALLOW_ALL,
      },
      minimumProtocolVersion: cloudfront.SecurityPolicyProtocol.TLS_V1,
    });
  }
}
