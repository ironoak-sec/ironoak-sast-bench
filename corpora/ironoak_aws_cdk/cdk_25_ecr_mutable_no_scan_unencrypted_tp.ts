import * as cdk from 'aws-cdk-lib';
import * as ecr from 'aws-cdk-lib/aws-ecr';
import { Construct } from 'constructs';

export class MutableEcrRepoStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new ecr.Repository(this, 'ServiceImages', {
      imageScanOnPush: false,
      imageTagMutability: ecr.TagMutability.MUTABLE,
    });
  }
}
