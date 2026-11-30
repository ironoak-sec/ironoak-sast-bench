import * as cdk from 'aws-cdk-lib';
import * as apigateway from 'aws-cdk-lib/aws-apigateway';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class OpenAdminApiStack extends cdk.Stack {
  constructor(scope: Construct, id: string, handler: lambda.IFunction) {
    super(scope, id);
    const api = new apigateway.RestApi(this, 'AdminRestApi');
    const admin = api.root.addResource('admin');
    admin.addMethod('DELETE', new apigateway.LambdaIntegration(handler), {
      authorizationType: apigateway.AuthorizationType.NONE,
      apiKeyRequired: false,
    });
  }
}
