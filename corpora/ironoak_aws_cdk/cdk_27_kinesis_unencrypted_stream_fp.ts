import * as cdk from 'aws-cdk-lib';
import * as kinesis from 'aws-cdk-lib/aws-kinesis';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class EncryptedTelemetryStreamStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const streamKey = new kms.Key(this, 'StreamKey', { enableKeyRotation: true });
    new kinesis.Stream(this, 'ClickstreamEvents', {
      shardCount: 2,
      encryption: kinesis.StreamEncryption.KMS,
      encryptionKey: streamKey,
    });
  }
}
