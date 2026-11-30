import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class UnauthLambdaUrlStack extends cdk.Stack {
  constructor(scope: Construct, id: string, fn: lambda.IFunction) {
    super(scope, id);
    fn.addFunctionUrl({
      authType: lambda.FunctionUrlAuthType.NONE,
      cors: {
        allowedOrigins: ['*'],
        allowCredentials: true,
      },
    });
  }
}
