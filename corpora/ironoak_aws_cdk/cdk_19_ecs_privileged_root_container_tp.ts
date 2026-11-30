import * as cdk from 'aws-cdk-lib';
import * as ecs from 'aws-cdk-lib/aws-ecs';
import { Construct } from 'constructs';

export class PrivilegedEcsTaskStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const taskDef = new ecs.Ec2TaskDefinition(this, 'ApiTaskDef');
    taskDef.addContainer('ApiContainer', {
      image: ecs.ContainerImage.fromRegistry('acme/api:latest'),
      memoryLimitMiB: 512,
      privileged: true,
      readonlyRootFilesystem: false,
      user: 'root',
    });
  }
}
