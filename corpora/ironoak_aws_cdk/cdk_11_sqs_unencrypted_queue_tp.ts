import * as cdk from 'aws-cdk-lib';
import * as sqs from 'aws-cdk-lib/aws-sqs';
import { Construct } from 'constructs';

export class PlaintextQueueStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new sqs.Queue(this, 'PaymentEventsQueue', {
      encryption: sqs.QueueEncryption.UNENCRYPTED,
      enforceSSL: false,
    });
  }
}
