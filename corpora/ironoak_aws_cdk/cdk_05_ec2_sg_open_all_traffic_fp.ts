import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class ScopedWorkerSgStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc, albSg: ec2.ISecurityGroup) {
    super(scope, id);
    const sg = new ec2.SecurityGroup(this, 'WorkerSG', { vpc, allowAllOutbound: false });
    sg.addIngressRule(albSg, ec2.Port.tcp(8443), 'Allow TLS traffic from internal ALB only');
  }
}
