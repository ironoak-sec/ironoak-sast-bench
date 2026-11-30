import * as cdk from 'aws-cdk-lib';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class ScopedAssumeRoleStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new iam.Role(this, 'CrossAccountSupportRole', {
      assumedBy: new iam.AccountPrincipal('111122223333').withConditions({
        StringEquals: { 'sts:ExternalId': 'acme-audit-2026' },
      }),
      managedPolicies: [
        iam.ManagedPolicy.fromAwsManagedPolicyName('SecurityAudit'),
      ],
    });
  }
}
