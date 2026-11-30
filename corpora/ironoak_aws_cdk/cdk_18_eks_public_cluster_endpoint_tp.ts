import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as eks from 'aws-cdk-lib/aws-eks';
import { Construct } from 'constructs';

export class PublicEksClusterStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    new eks.Cluster(this, 'ProdEks', {
      vpc,
      version: eks.KubernetesVersion.V1_30,
      endpointAccess: eks.EndpointAccess.PUBLIC,
      clusterLogging: [],
    });
  }
}
