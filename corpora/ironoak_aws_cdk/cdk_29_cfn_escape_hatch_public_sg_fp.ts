import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class CfnScopedRdpStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpcId: string) {
    super(scope, id);
    new ec2.CfnSecurityGroup(this, 'WindowsAdminSg', {
      vpcId,
      groupDescription: 'Windows admin access from corporate bastion',
      securityGroupIngress: [
        { ipProtocol: 'tcp', fromPort: 3389, toPort: 3389, cidrIp: '10.80.12.0/24' },
      ],
    });
  }
}
