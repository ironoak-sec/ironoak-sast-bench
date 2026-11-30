import * as cdk from 'aws-cdk-lib';
import * as logs from 'aws-cdk-lib/aws-logs';
import { Construct } from 'constructs';

export class UnencryptedLogsStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new logs.LogGroup(this, 'AuthServiceLogs', {
      logGroupName: '/acme/prod/auth-service',
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });
  }
}
