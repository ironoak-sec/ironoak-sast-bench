import * as cdk from 'aws-cdk-lib';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class LeastPrivilegeRoleStack extends cdk.Stack {
  constructor(scope: Construct, id: string, bucketArn: string) {
    super(scope, id);
    const role = new iam.Role(this, 'BatchWorkerRole', {
      assumedBy: new iam.ServicePrincipal('ecs-tasks.amazonaws.com'),
    });
    role.addToPolicy(new iam.PolicyStatement({
      effect: iam.Effect.ALLOW,
      actions: ['s3:GetObject', 's3:PutObject'],
      resources: [`${bucketArn}/exports/*`],
    }));
  }
}
