import * as cdk from 'aws-cdk-lib';
import * as redshift from 'aws-cdk-lib/aws-redshift';
import { Construct } from 'constructs';

export class InsecureRedshiftStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new redshift.CfnCluster(this, 'AnalyticsWarehouse', {
      clusterType: 'single-node',
      dbName: 'analytics',
      masterUsername: 'whadmin',
      masterUserPassword: 'HardcodedRedshiftPassword123!',
      nodeType: 'ra3.xlplus',
      encrypted: false,
      publiclyAccessible: true,
    });
  }
}
