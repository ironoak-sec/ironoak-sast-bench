import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as sns from 'aws-cdk-lib/aws-sns';
import { Construct } from 'constructs';

export class EncryptedAlertsTopicStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const topicKey = new kms.Key(this, 'TopicKey', { enableKeyRotation: true });
    new sns.Topic(this, 'SecurityAlertsTopic', {
      displayName: 'Security Alerts',
      masterKey: topicKey,
      enforceSSL: true,
    });
  }
}
