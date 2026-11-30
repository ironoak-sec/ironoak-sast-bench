import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class EncryptedArchiveStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    const cmk = new kms.Key(this, 'ArchiveKey', { enableKeyRotation: true });
    new s3.Bucket(this, 'PatientRecordsArchive', {
      encryption: s3.BucketEncryption.KMS,
      encryptionKey: cmk,
      enforceSSL: true,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
    });
  }
}
