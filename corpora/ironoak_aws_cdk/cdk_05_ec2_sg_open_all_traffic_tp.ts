import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class WideOpenWorkerSgStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    const sg = new ec2.SecurityGroup(this, 'WorkerSG', { vpc });
    sg.addIngressRule(ec2.Peer.anyIpv4(), ec2.Port.allTraffic(), 'Open all IPv4');
    sg.addIngressRule(ec2.Peer.anyIpv6(), ec2.Port.allTraffic(), 'Open all IPv6');
  }
}
