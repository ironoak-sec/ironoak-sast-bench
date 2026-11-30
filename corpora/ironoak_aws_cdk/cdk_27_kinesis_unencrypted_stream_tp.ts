import * as cdk from 'aws-cdk-lib';
import * as kinesis from 'aws-cdk-lib/aws-kinesis';
import { Construct } from 'constructs';

export class PlaintextTelemetryStreamStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new kinesis.Stream(this, 'ClickstreamEvents', {
      shardCount: 2,
      encryption: kinesis.StreamEncryption.UNENCRYPTED,
    });
  }
}
