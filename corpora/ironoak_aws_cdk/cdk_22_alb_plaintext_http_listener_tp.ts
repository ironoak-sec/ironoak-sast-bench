import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as elbv2 from 'aws-cdk-lib/aws-elasticloadbalancingv2';
import { Construct } from 'constructs';

export class CleartextAlbStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc, targetGroup: elbv2.IApplicationTargetGroup) {
    super(scope, id);
    const alb = new elbv2.ApplicationLoadBalancer(this, 'WebAlb', {
      vpc,
      internetFacing: true,
      dropInvalidHeaderFields: false,
    });
    alb.addListener('HttpListener', {
      port: 80,
      protocol: elbv2.ApplicationProtocol.HTTP,
      defaultTargetGroups: [targetGroup],
    });
  }
}
