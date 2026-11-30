import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as redshift from 'aws-cdk-lib/aws-redshift';
import * as secretsmanager from 'aws-cdk-lib/aws-secretsmanager';
import { Construct } from 'constructs';

export class HardenedRedshiftStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const key = new kms.Key(this, 'WarehouseKey', { enableKeyRotation: true });
    const secret = new secretsmanager.Secret(this, 'WarehouseAdminSecret');
    new redshift.CfnCluster(this, 'AnalyticsWarehouse', {
      clusterType: 'multi-node',
      numberOfNodes: 2,
      dbName: 'analytics',
      masterUsername: 'whadmin',
      masterUserPassword: secret.secretValue.unsafeUnwrap(),
      nodeType: 'ra3.xlplus',
      encrypted: true,
      kmsKeyId: key.keyId,
      publiclyAccessible: false,
    });
  }
}
