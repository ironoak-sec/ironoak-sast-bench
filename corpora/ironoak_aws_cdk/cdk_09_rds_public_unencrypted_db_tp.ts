import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as rds from 'aws-cdk-lib/aws-rds';
import { Construct } from 'constructs';

export class InsecureRdsStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    new rds.DatabaseInstance(this, 'OrdersDb', {
      engine: rds.DatabaseInstanceEngine.postgres({ version: rds.PostgresEngineVersion.VER_16 }),
      vpc,
      publiclyAccessible: true,
      storageEncrypted: false,
      deletionProtection: false,
      backupRetention: cdk.Duration.days(0),
      credentials: rds.Credentials.fromPassword('dbadmin', cdk.SecretValue.unsafePlainText('ProdDbPass!9988')),
    });
  }
}
