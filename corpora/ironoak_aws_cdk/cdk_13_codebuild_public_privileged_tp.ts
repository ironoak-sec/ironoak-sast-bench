import * as cdk from 'aws-cdk-lib';
import * as codebuild from 'aws-cdk-lib/aws-codebuild';
import { Construct } from 'constructs';

export class InsecureBuildPipelineStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new codebuild.Project(this, 'ReleaseBuilder', {
      badge: true,
      environment: {
        buildImage: codebuild.LinuxBuildImage.STANDARD_7_0,
        privileged: true,
      },
    });
  }
}
