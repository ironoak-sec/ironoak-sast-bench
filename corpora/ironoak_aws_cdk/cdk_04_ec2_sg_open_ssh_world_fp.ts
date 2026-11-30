import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class RestrictedBastionSgStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    const sg = new ec2.SecurityGroup(this, 'BastionSG', {
      vpc,
      allowAllOutbound: false,
    });
    sg.addIngressRule(ec2.Peer.ipv4('10.24.0.0/16'), ec2.Port.tcp(22), 'Allow SSH from corporate VPN CIDR');
  }
}
