import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as efs from 'aws-cdk-lib/aws-efs';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class EncryptedEfsStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    const efsKey = new kms.Key(this, 'EfsKey', { enableKeyRotation: true });
    new efs.FileSystem(this, 'SharedUploadsEfs', {
      vpc,
      encrypted: true,
      kmsKey: efsKey,
      enableAutomaticBackups: true,
    });
  }
}
