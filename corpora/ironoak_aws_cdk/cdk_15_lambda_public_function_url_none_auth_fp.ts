import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class IamAuthLambdaUrlStack extends cdk.Stack {
  constructor(scope: Construct, id: string, fn: lambda.IFunction) {
    super(scope, id);
    fn.addFunctionUrl({
      authType: lambda.FunctionUrlAuthType.AWS_IAM,
      cors: {
        allowedOrigins: ['https://app.example.com'],
        allowCredentials: false,
      },
    });
  }
}
