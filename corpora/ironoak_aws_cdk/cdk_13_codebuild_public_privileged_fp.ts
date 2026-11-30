import * as cdk from 'aws-cdk-lib';
import * as codebuild from 'aws-cdk-lib/aws-codebuild';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class HardenedBuildPipelineStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const key = new kms.Key(this, 'BuildKey', { enableKeyRotation: true });
    new codebuild.Project(this, 'ReleaseBuilder', {
      badge: false,
      encryptionKey: key,
      environment: {
        buildImage: codebuild.LinuxBuildImage.STANDARD_7_0,
        privileged: false,
      },
    });
  }
}
