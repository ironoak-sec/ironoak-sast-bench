import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class InsecureLambdaEnvStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new lambda.Function(this, 'BillingWebhookFn', {
      runtime: lambda.Runtime.NODEJS_20_X,
      handler: 'index.handler',
      code: lambda.Code.fromAsset('dist/webhook'),
      environment: {
        AWS_ACCESS_KEY_ID: 'AKIAIOSFODNN7EXAMPLE',
        DB_PASSWORD: 'SuperSecretProdPassword!2026',
        JWT_SIGNING_SECRET: 'hardcoded_lambda_jwt_signing_key_998877665544',
      },
    });
  }
}
