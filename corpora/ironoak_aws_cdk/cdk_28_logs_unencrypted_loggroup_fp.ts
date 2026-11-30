import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as logs from 'aws-cdk-lib/aws-logs';
import { Construct } from 'constructs';

export class EncryptedLogsStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const logKey = new kms.Key(this, 'LogKey', { enableKeyRotation: true });
    new logs.LogGroup(this, 'AuthServiceLogs', {
      logGroupName: '/acme/prod/auth-service',
      encryptionKey: logKey,
      retention: logs.RetentionDays.ONE_YEAR,
      removalPolicy: cdk.RemovalPolicy.RETAIN,
    });
  }
}
