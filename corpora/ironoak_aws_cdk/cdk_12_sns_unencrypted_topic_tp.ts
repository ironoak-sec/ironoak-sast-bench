import * as cdk from 'aws-cdk-lib';
import * as sns from 'aws-cdk-lib/aws-sns';
import { Construct } from 'constructs';

export class UnencryptedAlertsTopicStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new sns.Topic(this, 'SecurityAlertsTopic', {
      displayName: 'Security Alerts',
      enforceSSL: false,
    });
  }
}
