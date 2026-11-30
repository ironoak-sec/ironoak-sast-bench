import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as efs from 'aws-cdk-lib/aws-efs';
import { Construct } from 'constructs';

export class PlaintextEfsStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    new efs.FileSystem(this, 'SharedUploadsEfs', {
      vpc,
      encrypted: false,
      enableAutomaticBackups: false,
    });
  }
}
