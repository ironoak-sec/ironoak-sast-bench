import * as cdk from 'aws-cdk-lib';
import * as cloudtrail from 'aws-cdk-lib/aws-cloudtrail';
import { Construct } from 'constructs';

export class WeakAuditTrailStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new cloudtrail.Trail(this, 'OrgAuditTrail', {
      enableFileValidation: false,
      isMultiRegionTrail: false,
      includeGlobalServiceEvents: false,
    });
  }
}
