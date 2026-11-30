import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import * as secretsmanager from 'aws-cdk-lib/aws-secretsmanager';
import { Construct } from 'constructs';

export class SecretManagerLambdaStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const secret = new secretsmanager.Secret(this, 'WebhookSecret');
    const fn = new lambda.Function(this, 'BillingWebhookFn', {
      runtime: lambda.Runtime.NODEJS_20_X,
      handler: 'index.handler',
      code: lambda.Code.fromAsset('dist/webhook'),
      environment: {
        SECRET_ARN: secret.secretArn,
      },
    });
    secret.grantRead(fn);
  }
}
