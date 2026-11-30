import * as cdk from 'aws-cdk-lib';
import * as cloudtrail from 'aws-cdk-lib/aws-cloudtrail';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class HardenedAuditTrailStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const trailKey = new kms.Key(this, 'TrailKey', { enableKeyRotation: true });
    new cloudtrail.Trail(this, 'OrgAuditTrail', {
      enableFileValidation: true,
      isMultiRegionTrail: true,
      includeGlobalServiceEvents: true,
      encryptionKey: trailKey,
    });
  }
}
