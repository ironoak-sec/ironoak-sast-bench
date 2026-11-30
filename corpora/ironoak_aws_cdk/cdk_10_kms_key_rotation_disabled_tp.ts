import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class StaticKmsKeyStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new kms.Key(this, 'PaymentsMasterKey', {
      enableKeyRotation: false,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });
  }
}
