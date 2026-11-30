import * as cdk from 'aws-cdk-lib';
import * as opensearch from 'aws-cdk-lib/aws-opensearchservice';
import { Construct } from 'constructs';

export class InsecureSearchDomainStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new opensearch.Domain(this, 'AuditSearch', {
      version: opensearch.EngineVersion.OPENSEARCH_2_11,
      encryptionAtRest: { enabled: false },
      nodeToNodeEncryption: false,
      enforceHttps: false,
    });
  }
}
