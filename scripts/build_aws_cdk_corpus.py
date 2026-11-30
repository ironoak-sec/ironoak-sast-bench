#!/usr/bin/env python3
"""Build `corpora/ironoak_aws_cdk/` — 100 strictly unique, realistic AWS CDK v2 SAST cases (50 TP / 50 TN).

Covers programmatic Infrastructure-as-Code (the TypeScript & Python alternative to
Terraform HCL and CloudFormation YAML/JSON):
  - 60 TypeScript AWS CDK v2 (`aws-cdk-lib`) cases: 30 TP / 30 TN
  - 40 Python AWS CDK v2 (`aws_cdk`) cases:         20 TP / 20 TN

Every case is 100% structurally unique (zero rename-clone padding), uses authentic
AWS CDK v2 APIs aligned with `cdk-nag` AwsSolutions security rules, and pairs every
misconfigured construct with a genuinely hardened counterpart of the same AWS resource.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "corpora" / "ironoak_aws_cdk"

# Each entry: (slug, lang, cwe, cwe_family, description, tp_code, tn_code)
PAIRS: list[tuple[str, str, str, str, str, str, str]] = [
    # =========================================================================
    # TYPESCRIPT AWS CDK v2 (30 TP / 30 TN = 60 cases)
    # =========================================================================
    (
        "s3_public_read_bucket",
        "typescript",
        "CWE-732",
        "misconfig",
        "S3 Bucket with publicReadAccess and unrestricted BlockPublicAccess",
        """\
import * as cdk from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class PublicAssetsBucketStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    const bucket = new s3.Bucket(this, 'CustomerReportsBucket', {
      publicReadAccess: true,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ACLS,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });
    bucket.grantPublicAccess('*', 's3:GetObject');
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class PrivateAssetsBucketStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    new s3.Bucket(this, 'CustomerReportsBucket', {
      publicReadAccess: false,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
      enforceSSL: true,
      encryption: s3.BucketEncryption.S3_MANAGED,
      versioned: true,
    });
  }
}
""",
    ),
    (
        "s3_missing_ssl_enforcement",
        "typescript",
        "CWE-319",
        "crypto",
        "S3 Bucket allowing plaintext HTTP transport (enforceSSL: false)",
        """\
import * as cdk from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class InsecureTransportBucketStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    new s3.Bucket(this, 'BillingExportBucket', {
      enforceSSL: false,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
      versioned: true,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class EnforcedTlsBucketStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    new s3.Bucket(this, 'BillingExportBucket', {
      enforceSSL: true,
      minimumTLSVersion: 1.2,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
      encryption: s3.BucketEncryption.KMS_MANAGED,
      versioned: true,
    });
  }
}
""",
    ),
    (
        "s3_unencrypted_bucket",
        "typescript",
        "CWE-311",
        "crypto",
        "S3 Bucket configured with BucketEncryption.UNENCRYPTED",
        """\
import * as cdk from 'aws-cdk-lib';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class UnencryptedArchiveStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    new s3.Bucket(this, 'PatientRecordsArchive', {
      encryption: s3.BucketEncryption.UNENCRYPTED,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class EncryptedArchiveStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);
    const cmk = new kms.Key(this, 'ArchiveKey', { enableKeyRotation: true });
    new s3.Bucket(this, 'PatientRecordsArchive', {
      encryption: s3.BucketEncryption.KMS,
      encryptionKey: cmk,
      enforceSSL: true,
      blockPublicAccess: s3.BlockPublicAccess.BLOCK_ALL,
    });
  }
}
""",
    ),
    (
        "ec2_sg_open_ssh_world",
        "typescript",
        "CWE-284",
        "misconfig",
        "EC2 SecurityGroup allowing SSH port 22 from 0.0.0.0/0",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class OpenBastionSgStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    const sg = new ec2.SecurityGroup(this, 'BastionSG', { vpc });
    sg.addIngressRule(ec2.Peer.anyIpv4(), ec2.Port.tcp(22), 'Allow SSH from anywhere');
  }
}
""",
        """\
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
""",
    ),
    (
        "ec2_sg_open_all_traffic",
        "typescript",
        "CWE-284",
        "misconfig",
        "EC2 SecurityGroup allowing all ports from any IPv4 and IPv6 address",
        """\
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
""",
        """\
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
""",
    ),
    (
        "ec2_imdsv1_unencrypted_ebs",
        "typescript",
        "CWE-311",
        "crypto",
        "EC2 Instance allowing IMDSv1 and unencrypted EBS root volume",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class LegacyComputeStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    new ec2.Instance(this, 'AppNode', {
      vpc,
      instanceType: ec2.InstanceType.of(ec2.InstanceClass.T3, ec2.InstanceSize.MEDIUM),
      machineImage: ec2.MachineImage.latestAmazonLinux2023(),
      requireImdsv2: false,
      blockDevices: [
        {
          deviceName: '/dev/xvda',
          volume: ec2.BlockDeviceVolume.ebs(50, { encrypted: false }),
        },
      ],
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class HardenedComputeStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    new ec2.Instance(this, 'AppNode', {
      vpc,
      instanceType: ec2.InstanceType.of(ec2.InstanceClass.T3, ec2.InstanceSize.MEDIUM),
      machineImage: ec2.MachineImage.latestAmazonLinux2023(),
      requireImdsv2: true,
      blockDevices: [
        {
          deviceName: '/dev/xvda',
          volume: ec2.BlockDeviceVolume.ebs(50, { encrypted: true }),
        },
      ],
    });
  }
}
""",
    ),
    (
        "iam_wildcard_admin_policy",
        "typescript",
        "CWE-250",
        "misconfig",
        "IAM PolicyStatement granting wildcard actions '*' on all resources '*'",
        """\
import * as cdk from 'aws-cdk-lib';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class OverprivilegedRoleStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const role = new iam.Role(this, 'BatchWorkerRole', {
      assumedBy: new iam.ServicePrincipal('ecs-tasks.amazonaws.com'),
    });
    role.addToPolicy(new iam.PolicyStatement({
      effect: iam.Effect.ALLOW,
      actions: ['*'],
      resources: ['*'],
    }));
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class LeastPrivilegeRoleStack extends cdk.Stack {
  constructor(scope: Construct, id: string, bucketArn: string) {
    super(scope, id);
    const role = new iam.Role(this, 'BatchWorkerRole', {
      assumedBy: new iam.ServicePrincipal('ecs-tasks.amazonaws.com'),
    });
    role.addToPolicy(new iam.PolicyStatement({
      effect: iam.Effect.ALLOW,
      actions: ['s3:GetObject', 's3:PutObject'],
      resources: [`${bucketArn}/exports/*`],
    }));
  }
}
""",
    ),
    (
        "iam_wildcard_trust_principal",
        "typescript",
        "CWE-285",
        "misconfig",
        "IAM Role trust policy allowing AnyPrincipal ('*') to assume role",
        """\
import * as cdk from 'aws-cdk-lib';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class WildcardAssumeRoleStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new iam.Role(this, 'CrossAccountSupportRole', {
      assumedBy: new iam.AnyPrincipal(),
      managedPolicies: [
        iam.ManagedPolicy.fromAwsManagedPolicyName('AdministratorAccess'),
      ],
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class ScopedAssumeRoleStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new iam.Role(this, 'CrossAccountSupportRole', {
      assumedBy: new iam.AccountPrincipal('111122223333').withConditions({
        StringEquals: { 'sts:ExternalId': 'acme-audit-2026' },
      }),
      managedPolicies: [
        iam.ManagedPolicy.fromAwsManagedPolicyName('SecurityAudit'),
      ],
    });
  }
}
""",
    ),
    (
        "rds_public_unencrypted_db",
        "typescript",
        "CWE-311",
        "crypto",
        "RDS DatabaseInstance publicly accessible and unencrypted with hardcoded password",
        """\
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
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as rds from 'aws-cdk-lib/aws-rds';
import { Construct } from 'constructs';

export class HardenedRdsStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    new rds.DatabaseInstance(this, 'OrdersDb', {
      engine: rds.DatabaseInstanceEngine.postgres({ version: rds.PostgresEngineVersion.VER_16 }),
      vpc,
      vpcSubnets: { subnetType: ec2.SubnetType.PRIVATE_ISOLATED },
      publiclyAccessible: false,
      storageEncrypted: true,
      deletionProtection: true,
      multiAz: true,
      backupRetention: cdk.Duration.days(14),
      credentials: rds.Credentials.fromGeneratedSecret('dbadmin'),
    });
  }
}
""",
    ),
    (
        "kms_key_rotation_disabled",
        "typescript",
        "CWE-326",
        "crypto",
        "KMS Customer Managed Key with automatic key rotation disabled",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class StaticKmsKeyStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new kms.Key(this, 'PaymentsMasterKey', {
      enableKeyRotation: false,
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class RotatingKmsKeyStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new kms.Key(this, 'PaymentsMasterKey', {
      enableKeyRotation: true,
      rotationPeriod: cdk.Duration.days(90),
      removalPolicy: cdk.RemovalPolicy.RETAIN,
    });
  }
}
""",
    ),
    (
        "sqs_unencrypted_queue",
        "typescript",
        "CWE-311",
        "crypto",
        "SQS Queue configured with QueueEncryption.UNENCRYPTED and no SSL enforcement",
        """\
import * as cdk from 'aws-cdk-lib';
import * as sqs from 'aws-cdk-lib/aws-sqs';
import { Construct } from 'constructs';

export class PlaintextQueueStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new sqs.Queue(this, 'PaymentEventsQueue', {
      encryption: sqs.QueueEncryption.UNENCRYPTED,
      enforceSSL: false,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as sqs from 'aws-cdk-lib/aws-sqs';
import { Construct } from 'constructs';

export class EncryptedQueueStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const key = new kms.Key(this, 'QueueKey', { enableKeyRotation: true });
    new sqs.Queue(this, 'PaymentEventsQueue', {
      encryption: sqs.QueueEncryption.KMS,
      encryptionMasterKey: key,
      enforceSSL: true,
    });
  }
}
""",
    ),
    (
        "sns_unencrypted_topic",
        "typescript",
        "CWE-311",
        "crypto",
        "SNS Topic without KMS encryption and allowing non-SSL subscribers",
        """\
import * as cdk from 'aws-cdk-lib';
import * as sns from 'aws-cdk-lib/aws-sns';
import { Construct } from 'constructs';

export class UnencryptedAlertsTopicStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new sns.Topic(this, 'SecurityAlertsTopic', {
      displayName: 'Security Alerts',
      enforceSSL: false,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as sns from 'aws-cdk-lib/aws-sns';
import { Construct } from 'constructs';

export class EncryptedAlertsTopicStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const topicKey = new kms.Key(this, 'TopicKey', { enableKeyRotation: true });
    new sns.Topic(this, 'SecurityAlertsTopic', {
      displayName: 'Security Alerts',
      masterKey: topicKey,
      enforceSSL: true,
    });
  }
}
""",
    ),
    (
        "codebuild_public_privileged",
        "typescript",
        "CWE-250",
        "misconfig",
        "CodeBuild Project with public build badge and privileged root container mode",
        """\
import * as cdk from 'aws-cdk-lib';
import * as codebuild from 'aws-cdk-lib/aws-codebuild';
import { Construct } from 'constructs';

export class InsecureBuildPipelineStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new codebuild.Project(this, 'ReleaseBuilder', {
      badge: true,
      environment: {
        buildImage: codebuild.LinuxBuildImage.STANDARD_7_0,
        privileged: true,
      },
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as codebuild from 'aws-cdk-lib/aws-codebuild';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class HardenedBuildPipelineStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const key = new kms.Key(this, 'BuildKey', { enableKeyRotation: true });
    new codebuild.Project(this, 'ReleaseBuilder', {
      badge: false,
      encryptionKey: key,
      environment: {
        buildImage: codebuild.LinuxBuildImage.STANDARD_7_0,
        privileged: false,
      },
    });
  }
}
""",
    ),
    (
        "lambda_hardcoded_secret_env",
        "typescript",
        "CWE-798",
        "secrets",
        "Lambda Function embedding hardcoded API secret and DB password in environment",
        """\
import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class InsecureLambdaEnvStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new lambda.Function(this, 'BillingWebhookFn', {
      runtime: lambda.Runtime.NODEJS_20_X,
      handler: 'index.handler',
      code: lambda.Code.fromAsset('dist/webhook'),
      environment: {
        AWS_ACCESS_KEY_ID: 'AKIAIOSFODNN7EXAMPLE',
        DB_PASSWORD: 'SuperSecretProdPassword!2026',
        JWT_SIGNING_SECRET: 'hardcoded_lambda_jwt_signing_key_998877665544',
      },
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import * as secretsmanager from 'aws-cdk-lib/aws-secretsmanager';
import { Construct } from 'constructs';

export class SecretManagerLambdaStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const secret = new secretsmanager.Secret(this, 'WebhookSecret');
    const fn = new lambda.Function(this, 'BillingWebhookFn', {
      runtime: lambda.Runtime.NODEJS_20_X,
      handler: 'index.handler',
      code: lambda.Code.fromAsset('dist/webhook'),
      environment: {
        SECRET_ARN: secret.secretArn,
      },
    });
    secret.grantRead(fn);
  }
}
""",
    ),
    (
        "lambda_public_function_url_none_auth",
        "typescript",
        "CWE-306",
        "auth",
        "Lambda Function URL exposed publicly with FunctionUrlAuthType.NONE and wildcard CORS",
        """\
import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class UnauthLambdaUrlStack extends cdk.Stack {
  constructor(scope: Construct, id: string, fn: lambda.IFunction) {
    super(scope, id);
    fn.addFunctionUrl({
      authType: lambda.FunctionUrlAuthType.NONE,
      cors: {
        allowedOrigins: ['*'],
        allowCredentials: true,
      },
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class IamAuthLambdaUrlStack extends cdk.Stack {
  constructor(scope: Construct, id: string, fn: lambda.IFunction) {
    super(scope, id);
    fn.addFunctionUrl({
      authType: lambda.FunctionUrlAuthType.AWS_IAM,
      cors: {
        allowedOrigins: ['https://app.example.com'],
        allowCredentials: false,
      },
    });
  }
}
""",
    ),
    (
        "apigw_unauthenticated_method",
        "typescript",
        "CWE-306",
        "auth",
        "API Gateway REST endpoint configured with AuthorizationType.NONE",
        """\
import * as cdk from 'aws-cdk-lib';
import * as apigateway from 'aws-cdk-lib/aws-apigateway';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class OpenAdminApiStack extends cdk.Stack {
  constructor(scope: Construct, id: string, handler: lambda.IFunction) {
    super(scope, id);
    const api = new apigateway.RestApi(this, 'AdminRestApi');
    const admin = api.root.addResource('admin');
    admin.addMethod('DELETE', new apigateway.LambdaIntegration(handler), {
      authorizationType: apigateway.AuthorizationType.NONE,
      apiKeyRequired: false,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as apigateway from 'aws-cdk-lib/aws-apigateway';
import * as lambda from 'aws-cdk-lib/aws-lambda';
import { Construct } from 'constructs';

export class ProtectedAdminApiStack extends cdk.Stack {
  constructor(scope: Construct, id: string, handler: lambda.IFunction) {
    super(scope, id);
    const api = new apigateway.RestApi(this, 'AdminRestApi', {
      deployOptions: {
        loggingLevel: apigateway.MethodLoggingLevel.INFO,
        tracingEnabled: true,
      },
    });
    const admin = api.root.addResource('admin');
    admin.addMethod('DELETE', new apigateway.LambdaIntegration(handler), {
      authorizationType: apigateway.AuthorizationType.IAM,
      apiKeyRequired: true,
    });
  }
}
""",
    ),
    (
        "cloudfront_allow_http_weak_tls",
        "typescript",
        "CWE-319",
        "crypto",
        "CloudFront Distribution allowing plaintext HTTP and TLS 1.0",
        """\
import * as cdk from 'aws-cdk-lib';
import * as cloudfront from 'aws-cdk-lib/aws-cloudfront';
import * as origins from 'aws-cdk-lib/aws-cloudfront-origins';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class InsecureCdnStack extends cdk.Stack {
  constructor(scope: Construct, id: string, bucket: s3.IBucket) {
    super(scope, id);
    new cloudfront.Distribution(this, 'PortalDistribution', {
      defaultBehavior: {
        origin: new origins.S3Origin(bucket),
        viewerProtocolPolicy: cloudfront.ViewerProtocolPolicy.ALLOW_ALL,
      },
      minimumProtocolVersion: cloudfront.SecurityPolicyProtocol.TLS_V1,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as cloudfront from 'aws-cdk-lib/aws-cloudfront';
import * as origins from 'aws-cdk-lib/aws-cloudfront-origins';
import * as s3 from 'aws-cdk-lib/aws-s3';
import { Construct } from 'constructs';

export class HardenedCdnStack extends cdk.Stack {
  constructor(scope: Construct, id: string, bucket: s3.IBucket, logBucket: s3.IBucket) {
    super(scope, id);
    new cloudfront.Distribution(this, 'PortalDistribution', {
      defaultBehavior: {
        origin: origins.S3BucketOrigin.withOriginAccessControl(bucket),
        viewerProtocolPolicy: cloudfront.ViewerProtocolPolicy.REDIRECT_TO_HTTPS,
      },
      minimumProtocolVersion: cloudfront.SecurityPolicyProtocol.TLS_V1_2_2021,
      enableLogging: true,
      logBucket,
    });
  }
}
""",
    ),
    (
        "eks_public_cluster_endpoint",
        "typescript",
        "CWE-284",
        "misconfig",
        "EKS Cluster with unrestricted public API server endpoint and no control plane logging",
        """\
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
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as eks from 'aws-cdk-lib/aws-eks';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class PrivateEksClusterStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    const secretsKey = new kms.Key(this, 'EksSecretsKey', { enableKeyRotation: true });
    new eks.Cluster(this, 'ProdEks', {
      vpc,
      version: eks.KubernetesVersion.V1_30,
      endpointAccess: eks.EndpointAccess.PRIVATE,
      secretsEncryptionKey: secretsKey,
      clusterLogging: [
        eks.ClusterLoggingTypes.API,
        eks.ClusterLoggingTypes.AUDIT,
        eks.ClusterLoggingTypes.AUTHENTICATOR,
      ],
    });
  }
}
""",
    ),
    (
        "ecs_privileged_root_container",
        "typescript",
        "CWE-250",
        "misconfig",
        "ECS TaskDefinition running privileged root container with writable rootfs",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ecs from 'aws-cdk-lib/aws-ecs';
import { Construct } from 'constructs';

export class PrivilegedEcsTaskStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const taskDef = new ecs.Ec2TaskDefinition(this, 'ApiTaskDef');
    taskDef.addContainer('ApiContainer', {
      image: ecs.ContainerImage.fromRegistry('acme/api:latest'),
      memoryLimitMiB: 512,
      privileged: true,
      readonlyRootFilesystem: false,
      user: 'root',
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ecs from 'aws-cdk-lib/aws-ecs';
import { Construct } from 'constructs';

export class HardenedEcsTaskStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const taskDef = new ecs.FargateTaskDefinition(this, 'ApiTaskDef', {
      cpu: 512,
      memoryLimitMiB: 1024,
    });
    taskDef.addContainer('ApiContainer', {
      image: ecs.ContainerImage.fromRegistry('acme/api:2.4.1'),
      readonlyRootFilesystem: true,
      user: '10001:10001',
      logging: ecs.LogDrivers.awsLogs({ streamPrefix: 'api' }),
    });
  }
}
""",
    ),
    (
        "dynamodb_no_pitr_cmk",
        "typescript",
        "CWE-311",
        "crypto",
        "DynamoDB Table with default AWS-owned encryption and PITR disabled",
        """\
import * as cdk from 'aws-cdk-lib';
import * as dynamodb from 'aws-cdk-lib/aws-dynamodb';
import { Construct } from 'constructs';

export class UnprotectedLedgerTableStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new dynamodb.Table(this, 'LedgerTable', {
      partitionKey: { name: 'pk', type: dynamodb.AttributeType.STRING },
      encryption: dynamodb.TableEncryption.DEFAULT,
      pointInTimeRecovery: false,
      deletionProtection: false,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as dynamodb from 'aws-cdk-lib/aws-dynamodb';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class ProtectedLedgerTableStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const key = new kms.Key(this, 'LedgerKey', { enableKeyRotation: true });
    new dynamodb.Table(this, 'LedgerTable', {
      partitionKey: { name: 'pk', type: dynamodb.AttributeType.STRING },
      encryption: dynamodb.TableEncryption.CUSTOMER_MANAGED,
      encryptionKey: key,
      pointInTimeRecovery: true,
      deletionProtection: true,
    });
  }
}
""",
    ),
    (
        "efs_unencrypted_filesystem",
        "typescript",
        "CWE-311",
        "crypto",
        "EFS FileSystem created with encrypted: false",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as efs from 'aws-cdk-lib/aws-efs';
import { Construct } from 'constructs';

export class PlaintextEfsStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    new efs.FileSystem(this, 'SharedUploadsEfs', {
      vpc,
      encrypted: false,
      enableAutomaticBackups: false,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as efs from 'aws-cdk-lib/aws-efs';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class EncryptedEfsStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpc: ec2.IVpc) {
    super(scope, id);
    const efsKey = new kms.Key(this, 'EfsKey', { enableKeyRotation: true });
    new efs.FileSystem(this, 'SharedUploadsEfs', {
      vpc,
      encrypted: true,
      kmsKey: efsKey,
      enableAutomaticBackups: true,
    });
  }
}
""",
    ),
    (
        "alb_plaintext_http_listener",
        "typescript",
        "CWE-319",
        "crypto",
        "Internet-facing ApplicationLoadBalancer forwarding cleartext HTTP port 80",
        """\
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
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as acm from 'aws-cdk-lib/aws-certificatemanager';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as elbv2 from 'aws-cdk-lib/aws-elasticloadbalancingv2';
import { Construct } from 'constructs';

export class TlsAlbStack extends cdk.Stack {
  constructor(
    scope: Construct,
    id: string,
    vpc: ec2.IVpc,
    cert: acm.ICertificate,
    targetGroup: elbv2.IApplicationTargetGroup,
  ) {
    super(scope, id);
    const alb = new elbv2.ApplicationLoadBalancer(this, 'WebAlb', {
      vpc,
      internetFacing: true,
      dropInvalidHeaderFields: true,
    });
    alb.addListener('HttpsListener', {
      port: 443,
      protocol: elbv2.ApplicationProtocol.HTTPS,
      certificates: [cert],
      sslPolicy: elbv2.SslPolicy.RECOMMENDED_TLS,
      defaultTargetGroups: [targetGroup],
    });
  }
}
""",
    ),
    (
        "cloudtrail_no_validation_unencrypted",
        "typescript",
        "CWE-778",
        "logging",
        "CloudTrail Trail with log file validation disabled and single-region only",
        """\
import * as cdk from 'aws-cdk-lib';
import * as cloudtrail from 'aws-cdk-lib/aws-cloudtrail';
import { Construct } from 'constructs';

export class WeakAuditTrailStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new cloudtrail.Trail(this, 'OrgAuditTrail', {
      enableFileValidation: false,
      isMultiRegionTrail: false,
      includeGlobalServiceEvents: false,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as cloudtrail from 'aws-cdk-lib/aws-cloudtrail';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class HardenedAuditTrailStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const trailKey = new kms.Key(this, 'TrailKey', { enableKeyRotation: true });
    new cloudtrail.Trail(this, 'OrgAuditTrail', {
      enableFileValidation: true,
      isMultiRegionTrail: true,
      includeGlobalServiceEvents: true,
      encryptionKey: trailKey,
    });
  }
}
""",
    ),
    (
        "cognito_weak_password_no_mfa",
        "typescript",
        "CWE-521",
        "auth",
        "Cognito UserPool with weak 6-char password policy and MFA disabled",
        """\
import * as cdk from 'aws-cdk-lib';
import * as cognito from 'aws-cdk-lib/aws-cognito';
import { Construct } from 'constructs';

export class WeakCognitoPoolStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new cognito.UserPool(this, 'CustomerPool', {
      mfa: cognito.Mfa.OFF,
      passwordPolicy: {
        minLength: 6,
        requireDigits: false,
        requireSymbols: false,
        requireUppercase: false,
      },
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as cognito from 'aws-cdk-lib/aws-cognito';
import { Construct } from 'constructs';

export class StrongCognitoPoolStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new cognito.UserPool(this, 'CustomerPool', {
      mfa: cognito.Mfa.REQUIRED,
      mfaSecondFactor: { sms: false, otp: true },
      advancedSecurityMode: cognito.AdvancedSecurityMode.ENFORCED,
      passwordPolicy: {
        minLength: 14,
        requireDigits: true,
        requireSymbols: true,
        requireUppercase: true,
        requireLowercase: true,
      },
    });
  }
}
""",
    ),
    (
        "ecr_mutable_no_scan_unencrypted",
        "typescript",
        "CWE-693",
        "misconfig",
        "ECR Repository with mutable image tags and imageScanOnPush disabled",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ecr from 'aws-cdk-lib/aws-ecr';
import { Construct } from 'constructs';

export class MutableEcrRepoStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new ecr.Repository(this, 'ServiceImages', {
      imageScanOnPush: false,
      imageTagMutability: ecr.TagMutability.MUTABLE,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ecr from 'aws-cdk-lib/aws-ecr';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class ImmutableEcrRepoStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const key = new kms.Key(this, 'EcrKey', { enableKeyRotation: true });
    new ecr.Repository(this, 'ServiceImages', {
      imageScanOnPush: true,
      imageTagMutability: ecr.TagMutability.IMMUTABLE,
      encryption: ecr.RepositoryEncryption.KMS,
      encryptionKey: key,
    });
  }
}
""",
    ),
    (
        "opensearch_unencrypted_no_https",
        "typescript",
        "CWE-311",
        "crypto",
        "OpenSearch Domain without encryption at rest, node-to-node encryption, or HTTPS",
        """\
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
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as opensearch from 'aws-cdk-lib/aws-opensearchservice';
import { Construct } from 'constructs';

export class HardenedSearchDomainStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const key = new kms.Key(this, 'SearchKey', { enableKeyRotation: true });
    new opensearch.Domain(this, 'AuditSearch', {
      version: opensearch.EngineVersion.OPENSEARCH_2_11,
      encryptionAtRest: { enabled: true, kmsKey: key },
      nodeToNodeEncryption: true,
      enforceHttps: true,
      tlsSecurityPolicy: opensearch.TLSSecurityPolicy.TLS_1_2,
    });
  }
}
""",
    ),
    (
        "kinesis_unencrypted_stream",
        "typescript",
        "CWE-311",
        "crypto",
        "Kinesis Stream configured with StreamEncryption.UNENCRYPTED",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kinesis from 'aws-cdk-lib/aws-kinesis';
import { Construct } from 'constructs';

export class PlaintextTelemetryStreamStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new kinesis.Stream(this, 'ClickstreamEvents', {
      shardCount: 2,
      encryption: kinesis.StreamEncryption.UNENCRYPTED,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kinesis from 'aws-cdk-lib/aws-kinesis';
import * as kms from 'aws-cdk-lib/aws-kms';
import { Construct } from 'constructs';

export class EncryptedTelemetryStreamStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const streamKey = new kms.Key(this, 'StreamKey', { enableKeyRotation: true });
    new kinesis.Stream(this, 'ClickstreamEvents', {
      shardCount: 2,
      encryption: kinesis.StreamEncryption.KMS,
      encryptionKey: streamKey,
    });
  }
}
""",
    ),
    (
        "logs_unencrypted_loggroup",
        "typescript",
        "CWE-311",
        "crypto",
        "CloudWatch LogGroup without KMS encryption or retention policy",
        """\
import * as cdk from 'aws-cdk-lib';
import * as logs from 'aws-cdk-lib/aws-logs';
import { Construct } from 'constructs';

export class UnencryptedLogsStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    new logs.LogGroup(this, 'AuthServiceLogs', {
      logGroupName: '/acme/prod/auth-service',
      removalPolicy: cdk.RemovalPolicy.DESTROY,
    });
  }
}
""",
        """\
import * as cdk from 'aws-cdk-lib';
import * as kms from 'aws-cdk-lib/aws-kms';
import * as logs from 'aws-cdk-lib/aws-logs';
import { Construct } from 'constructs';

export class EncryptedLogsStack extends cdk.Stack {
  constructor(scope: Construct, id: string) {
    super(scope, id);
    const logKey = new kms.Key(this, 'LogKey', { enableKeyRotation: true });
    new logs.LogGroup(this, 'AuthServiceLogs', {
      logGroupName: '/acme/prod/auth-service',
      encryptionKey: logKey,
      retention: logs.RetentionDays.ONE_YEAR,
      removalPolicy: cdk.RemovalPolicy.RETAIN,
    });
  }
}
""",
    ),
    (
        "cfn_escape_hatch_public_sg",
        "typescript",
        "CWE-284",
        "misconfig",
        "L1 CfnSecurityGroup exposing RDP port 3389 to 0.0.0.0/0",
        """\
import * as cdk from 'aws-cdk-lib';
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import { Construct } from 'constructs';

export class CfnOpenRdpStack extends cdk.Stack {
  constructor(scope: Construct, id: string, vpcId: string) {
    super(scope, id);
    new ec2.CfnSecurityGroup(this, 'WindowsAdminSg', {
      vpcId,
      groupDescription: 'Windows admin access',
      securityGroupIngress: [
        { ipProtocol: 'tcp', fromPort: 3389, toPort: 3389, cidrIp: '0.0.0.0/0' },
      ],
    });
  }
}
""",
        """\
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
""",
    ),
    (
        "redshift_public_unencrypted",
        "typescript",
        "CWE-311",
        "crypto",
        "L1 Redshift CfnCluster publicly accessible and unencrypted with hardcoded password",
        """\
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
""",
        """\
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
""",
    ),
    # =========================================================================
    # PYTHON AWS CDK v2 (20 TP / 20 TN = 40 cases)
    # =========================================================================
    (
        "py_s3_public_bucket",
        "python",
        "CWE-732",
        "misconfig",
        "Python CDK S3 Bucket with public_read_access=True and enforce_ssl=False",
        """\
from aws_cdk import Stack, aws_s3 as s3
from constructs import Construct


class PublicDataLakeStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        bucket = s3.Bucket(
            self,
            "AnalyticsBucket",
            public_read_access=True,
            block_public_access=s3.BlockPublicAccess.BLOCK_ACLS,
            enforce_ssl=False,
        )
        bucket.grant_public_access()
""",
        """\
from aws_cdk import Stack, aws_s3 as s3
from constructs import Construct


class PrivateDataLakeStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        s3.Bucket(
            self,
            "AnalyticsBucket",
            public_read_access=False,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
            enforce_ssl=True,
            encryption=s3.BucketEncryption.KMS_MANAGED,
            versioned=True,
        )
""",
    ),
    (
        "py_s3_unencrypted_bucket",
        "python",
        "CWE-311",
        "crypto",
        "Python CDK S3 Bucket using BucketEncryption.UNENCRYPTED",
        """\
from aws_cdk import Stack, aws_s3 as s3
from constructs import Construct


class UnencryptedBackupBucketStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        s3.Bucket(
            self,
            "DatabaseBackups",
            encryption=s3.BucketEncryption.UNENCRYPTED,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
        )
""",
        """\
from aws_cdk import Stack, aws_kms as kms, aws_s3 as s3
from constructs import Construct


class EncryptedBackupBucketStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "BackupKey", enable_key_rotation=True)
        s3.Bucket(
            self,
            "DatabaseBackups",
            encryption=s3.BucketEncryption.KMS,
            encryption_key=key,
            enforce_ssl=True,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
        )
""",
    ),
    (
        "py_ec2_sg_open_ssh",
        "python",
        "CWE-284",
        "misconfig",
        "Python CDK EC2 SecurityGroup exposing SSH 22 to 0.0.0.0/0",
        """\
from aws_cdk import Stack, aws_ec2 as ec2
from constructs import Construct


class OpenAdminSgStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        sg = ec2.SecurityGroup(self, "AdminSg", vpc=vpc)
        sg.add_ingress_rule(ec2.Peer.any_ipv4(), ec2.Port.tcp(22), "Open SSH")
""",
        """\
from aws_cdk import Stack, aws_ec2 as ec2
from constructs import Construct


class RestrictedAdminSgStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        sg = ec2.SecurityGroup(self, "AdminSg", vpc=vpc, allow_all_outbound=False)
        sg.add_ingress_rule(ec2.Peer.ipv4("10.10.0.0/16"), ec2.Port.tcp(22), "VPN SSH")
""",
    ),
    (
        "py_ec2_sg_open_postgres",
        "python",
        "CWE-284",
        "misconfig",
        "Python CDK EC2 SecurityGroup exposing PostgreSQL 5432 to internet",
        """\
from aws_cdk import Stack, aws_ec2 as ec2
from constructs import Construct


class OpenPostgresSgStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        db_sg = ec2.SecurityGroup(self, "DbSg", vpc=vpc)
        db_sg.add_ingress_rule(ec2.Peer.any_ipv4(), ec2.Port.tcp(5432), "Public Postgres")
""",
        """\
from aws_cdk import Stack, aws_ec2 as ec2
from constructs import Construct


class InternalPostgresSgStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        vpc: ec2.IVpc,
        app_sg: ec2.ISecurityGroup,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)
        db_sg = ec2.SecurityGroup(self, "DbSg", vpc=vpc, allow_all_outbound=False)
        db_sg.add_ingress_rule(app_sg, ec2.Port.tcp(5432), "App tier only")
""",
    ),
    (
        "py_iam_wildcard_policy",
        "python",
        "CWE-250",
        "misconfig",
        "Python CDK IAM PolicyStatement granting '*' actions on '*' resources",
        """\
from aws_cdk import Stack, aws_iam as iam
from constructs import Construct


class WildcardLambdaRoleStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        role = iam.Role(
            self,
            "IngestRole",
            assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
        )
        role.add_to_policy(
            iam.PolicyStatement(
                effect=iam.Effect.ALLOW,
                actions=["*"],
                resources=["*"],
            )
        )
""",
        """\
from aws_cdk import Stack, aws_iam as iam
from constructs import Construct


class ScopedLambdaRoleStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, queue_arn: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        role = iam.Role(
            self,
            "IngestRole",
            assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
        )
        role.add_to_policy(
            iam.PolicyStatement(
                effect=iam.Effect.ALLOW,
                actions=["sqs:SendMessage"],
                resources=[queue_arn],
            )
        )
""",
    ),
    (
        "py_iam_any_principal_trust",
        "python",
        "CWE-285",
        "misconfig",
        "Python CDK IAM Role assumable by AnyPrincipal with PowerUserAccess",
        """\
from aws_cdk import Stack, aws_iam as iam
from constructs import Construct


class OpenTrustRoleStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        iam.Role(
            self,
            "PartnerRole",
            assumed_by=iam.AnyPrincipal(),
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name("PowerUserAccess"),
            ],
        )
""",
        """\
from aws_cdk import Stack, aws_iam as iam
from constructs import Construct


class RestrictedTrustRoleStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        iam.Role(
            self,
            "PartnerRole",
            assumed_by=iam.AccountPrincipal("444455556666").with_conditions(
                {"StringEquals": {"sts:ExternalId": "partner-sync-id"}}
            ),
            managed_policies=[
                iam.ManagedPolicy.from_aws_managed_policy_name("ReadOnlyAccess"),
            ],
        )
""",
    ),
    (
        "py_rds_public_unencrypted",
        "python",
        "CWE-311",
        "crypto",
        "Python CDK RDS DatabaseInstance publicly_accessible=True and storage_encrypted=False",
        """\
from aws_cdk import Duration, SecretValue, Stack, aws_ec2 as ec2, aws_rds as rds
from constructs import Construct


class PublicRdsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.DatabaseInstance(
            self,
            "CustomerDb",
            engine=rds.DatabaseInstanceEngine.mysql(version=rds.MysqlEngineVersion.VER_8_0),
            vpc=vpc,
            publicly_accessible=True,
            storage_encrypted=False,
            deletion_protection=False,
            backup_retention=Duration.days(0),
            credentials=rds.Credentials.from_password("admin", SecretValue.unsafe_plain_text("HardcodedRds!2026")),
        )
""",
        """\
from aws_cdk import Duration, Stack, aws_ec2 as ec2, aws_rds as rds
from constructs import Construct


class PrivateRdsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        rds.DatabaseInstance(
            self,
            "CustomerDb",
            engine=rds.DatabaseInstanceEngine.mysql(version=rds.MysqlEngineVersion.VER_8_0),
            vpc=vpc,
            vpc_subnets=ec2.SubnetSelection(subnet_type=ec2.SubnetType.PRIVATE_ISOLATED),
            publicly_accessible=False,
            storage_encrypted=True,
            deletion_protection=True,
            multi_az=True,
            backup_retention=Duration.days(14),
            credentials=rds.Credentials.from_generated_secret("admin"),
        )
""",
    ),
    (
        "py_kms_no_rotation",
        "python",
        "CWE-326",
        "crypto",
        "Python CDK KMS Key with enable_key_rotation=False",
        """\
from aws_cdk import RemovalPolicy, Stack, aws_kms as kms
from constructs import Construct


class StaticKmsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        kms.Key(
            self,
            "TokenSigningKey",
            enable_key_rotation=False,
            removal_policy=RemovalPolicy.DESTROY,
        )
""",
        """\
from aws_cdk import RemovalPolicy, Stack, aws_kms as kms
from constructs import Construct


class RotatingKmsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        kms.Key(
            self,
            "TokenSigningKey",
            enable_key_rotation=True,
            removal_policy=RemovalPolicy.RETAIN,
        )
""",
    ),
    (
        "py_sqs_unencrypted",
        "python",
        "CWE-311",
        "crypto",
        "Python CDK SQS Queue with QueueEncryption.UNENCRYPTED and enforce_ssl=False",
        """\
from aws_cdk import Stack, aws_sqs as sqs
from constructs import Construct


class PlaintextJobsQueueStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        sqs.Queue(
            self,
            "JobsQueue",
            encryption=sqs.QueueEncryption.UNENCRYPTED,
            enforce_ssl=False,
        )
""",
        """\
from aws_cdk import Stack, aws_kms as kms, aws_sqs as sqs
from constructs import Construct


class EncryptedJobsQueueStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "JobsQueueKey", enable_key_rotation=True)
        sqs.Queue(
            self,
            "JobsQueue",
            encryption=sqs.QueueEncryption.KMS,
            encryption_master_key=key,
            enforce_ssl=True,
        )
""",
    ),
    (
        "py_sns_unencrypted",
        "python",
        "CWE-311",
        "crypto",
        "Python CDK SNS Topic without KMS encryption or SSL enforcement",
        """\
from aws_cdk import Stack, aws_sns as sns
from constructs import Construct


class PlaintextNotifyTopicStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        sns.Topic(self, "BillingNotifications", enforce_ssl=False)
""",
        """\
from aws_cdk import Stack, aws_kms as kms, aws_sns as sns
from constructs import Construct


class EncryptedNotifyTopicStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "NotifyKey", enable_key_rotation=True)
        sns.Topic(self, "BillingNotifications", master_key=key, enforce_ssl=True)
""",
    ),
    (
        "py_lambda_hardcoded_secrets",
        "python",
        "CWE-798",
        "secrets",
        "Python CDK Lambda Function with hardcoded AWS key and API secret in environment",
        """\
from aws_cdk import Stack, aws_lambda as _lambda
from constructs import Construct


class HardcodedLambdaStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        _lambda.Function(
            self,
            "SyncWorker",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="worker.handler",
            code=_lambda.Code.from_asset("src/worker"),
            environment={
                "AWS_ACCESS_KEY_ID": "AKIAIOSFODNN7EXAMPLE",
                "API_TOKEN": "prod_sync_secret_token_a1b2c3d4e5f6g7h8",
                "DB_PASSWORD": "ProdSyncPassword!2026",
            },
        )
""",
        """\
from aws_cdk import Stack, aws_lambda as _lambda, aws_secretsmanager as secretsmanager
from constructs import Construct


class SecretRefLambdaStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        secret = secretsmanager.Secret(self, "SyncWorkerSecret")
        fn = _lambda.Function(
            self,
            "SyncWorker",
            runtime=_lambda.Runtime.PYTHON_3_12,
            handler="worker.handler",
            code=_lambda.Code.from_asset("src/worker"),
            environment={"SECRET_ARN": secret.secret_arn},
        )
        secret.grant_read(fn)
""",
    ),
    (
        "py_lambda_url_unauth",
        "python",
        "CWE-306",
        "auth",
        "Python CDK Lambda Function URL with FunctionUrlAuthType.NONE",
        """\
from aws_cdk import Stack, aws_lambda as _lambda
from constructs import Construct


class PublicLambdaUrlStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        fn.add_function_url(
            auth_type=_lambda.FunctionUrlAuthType.NONE,
            cors=_lambda.FunctionUrlCorsOptions(allowed_origins=["*"]),
        )
""",
        """\
from aws_cdk import Stack, aws_lambda as _lambda
from constructs import Construct


class IamLambdaUrlStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        fn.add_function_url(
            auth_type=_lambda.FunctionUrlAuthType.AWS_IAM,
            cors=_lambda.FunctionUrlCorsOptions(allowed_origins=["https://console.example.com"]),
        )
""",
    ),
    (
        "py_apigw_open_method",
        "python",
        "CWE-306",
        "auth",
        "Python CDK API Gateway method with AuthorizationType.NONE",
        """\
from aws_cdk import Stack, aws_apigateway as apigw, aws_lambda as _lambda
from constructs import Construct


class OpenApiStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        api = apigw.RestApi(self, "PaymentsApi")
        refunds = api.root.add_resource("refunds")
        refunds.add_method(
            "POST",
            apigw.LambdaIntegration(fn),
            authorization_type=apigw.AuthorizationType.NONE,
        )
""",
        """\
from aws_cdk import Stack, aws_apigateway as apigw, aws_lambda as _lambda
from constructs import Construct


class SecuredApiStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, fn: _lambda.IFunction, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        api = apigw.RestApi(
            self,
            "PaymentsApi",
            deploy_options=apigw.StageOptions(
                logging_level=apigw.MethodLoggingLevel.INFO,
                tracing_enabled=True,
            ),
        )
        refunds = api.root.add_resource("refunds")
        refunds.add_method(
            "POST",
            apigw.LambdaIntegration(fn),
            authorization_type=apigw.AuthorizationType.IAM,
            api_key_required=True,
        )
""",
    ),
    (
        "py_cloudfront_cleartext_http",
        "python",
        "CWE-319",
        "crypto",
        "Python CDK CloudFront Distribution allowing HTTP and TLS 1.0",
        """\
from aws_cdk import Stack, aws_cloudfront as cf, aws_cloudfront_origins as origins, aws_s3 as s3
from constructs import Construct


class CleartextCdnStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, bucket: s3.IBucket, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        cf.Distribution(
            self,
            "DocsCdn",
            default_behavior=cf.BehaviorOptions(
                origin=origins.S3Origin(bucket),
                viewer_protocol_policy=cf.ViewerProtocolPolicy.ALLOW_ALL,
            ),
            minimum_protocol_version=cf.SecurityPolicyProtocol.TLS_V1,
        )
""",
        """\
from aws_cdk import Stack, aws_cloudfront as cf, aws_cloudfront_origins as origins, aws_s3 as s3
from constructs import Construct


class HttpsCdnStack(Stack):
    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        bucket: s3.IBucket,
        log_bucket: s3.IBucket,
        **kwargs,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)
        cf.Distribution(
            self,
            "DocsCdn",
            default_behavior=cf.BehaviorOptions(
                origin=origins.S3BucketOrigin.with_origin_access_control(bucket),
                viewer_protocol_policy=cf.ViewerProtocolPolicy.REDIRECT_TO_HTTPS,
            ),
            minimum_protocol_version=cf.SecurityPolicyProtocol.TLS_V1_2_2021,
            enable_logging=True,
            log_bucket=log_bucket,
        )
""",
    ),
    (
        "py_ecs_privileged_container",
        "python",
        "CWE-250",
        "misconfig",
        "Python CDK ECS container running privileged as root with writable filesystem",
        """\
from aws_cdk import Stack, aws_ecs as ecs
from constructs import Construct


class PrivilegedWorkerStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        td = ecs.Ec2TaskDefinition(self, "WorkerTask")
        td.add_container(
            "Worker",
            image=ecs.ContainerImage.from_registry("acme/worker:latest"),
            memory_limit_mib=512,
            privileged=True,
            readonly_root_filesystem=False,
            user="root",
        )
""",
        """\
from aws_cdk import Stack, aws_ecs as ecs
from constructs import Construct


class HardenedWorkerStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        td = ecs.FargateTaskDefinition(self, "WorkerTask", cpu=512, memory_limit_mib=1024)
        td.add_container(
            "Worker",
            image=ecs.ContainerImage.from_registry("acme/worker:3.1.0"),
            readonly_root_filesystem=True,
            user="10001:10001",
            logging=ecs.LogDrivers.aws_logs(stream_prefix="worker"),
        )
""",
    ),
    (
        "py_eks_public_cluster",
        "python",
        "CWE-284",
        "misconfig",
        "Python CDK EKS Cluster with public endpoint access and no audit logging",
        """\
from aws_cdk import Stack, aws_ec2 as ec2, aws_eks as eks
from constructs import Construct


class PublicK8sStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        eks.Cluster(
            self,
            "PlatformEks",
            vpc=vpc,
            version=eks.KubernetesVersion.V1_30,
            endpoint_access=eks.EndpointAccess.PUBLIC,
            cluster_logging=[],
        )
""",
        """\
from aws_cdk import Stack, aws_ec2 as ec2, aws_eks as eks, aws_kms as kms
from constructs import Construct


class PrivateK8sStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "K8sSecretsKey", enable_key_rotation=True)
        eks.Cluster(
            self,
            "PlatformEks",
            vpc=vpc,
            version=eks.KubernetesVersion.V1_30,
            endpoint_access=eks.EndpointAccess.PRIVATE,
            secrets_encryption_key=key,
            cluster_logging=[eks.ClusterLoggingTypes.API, eks.ClusterLoggingTypes.AUDIT],
        )
""",
    ),
    (
        "py_codebuild_privileged_public",
        "python",
        "CWE-250",
        "misconfig",
        "Python CDK CodeBuild project with public badge and privileged mode",
        """\
from aws_cdk import Stack, aws_codebuild as codebuild
from constructs import Construct


class InsecureCiProjectStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        codebuild.Project(
            self,
            "CiBuild",
            badge=True,
            environment=codebuild.BuildEnvironment(
                build_image=codebuild.LinuxBuildImage.STANDARD_7_0,
                privileged=True,
            ),
        )
""",
        """\
from aws_cdk import Stack, aws_codebuild as codebuild, aws_kms as kms
from constructs import Construct


class HardenedCiProjectStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "CiBuildKey", enable_key_rotation=True)
        codebuild.Project(
            self,
            "CiBuild",
            badge=False,
            encryption_key=key,
            environment=codebuild.BuildEnvironment(
                build_image=codebuild.LinuxBuildImage.STANDARD_7_0,
                privileged=False,
            ),
        )
""",
    ),
    (
        "py_efs_unencrypted",
        "python",
        "CWE-311",
        "crypto",
        "Python CDK EFS FileSystem with encrypted=False",
        """\
from aws_cdk import Stack, aws_ec2 as ec2, aws_efs as efs
from constructs import Construct


class PlaintextEfsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        efs.FileSystem(self, "MediaVolume", vpc=vpc, encrypted=False, enable_automatic_backups=False)
""",
        """\
from aws_cdk import Stack, aws_ec2 as ec2, aws_efs as efs, aws_kms as kms
from constructs import Construct


class EncryptedEfsStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, vpc: ec2.IVpc, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "MediaVolumeKey", enable_key_rotation=True)
        efs.FileSystem(
            self,
            "MediaVolume",
            vpc=vpc,
            encrypted=True,
            kms_key=key,
            enable_automatic_backups=True,
        )
""",
    ),
    (
        "py_cloudtrail_disabled_validation",
        "python",
        "CWE-778",
        "logging",
        "Python CDK CloudTrail Trail with log file validation disabled",
        """\
from aws_cdk import Stack, aws_cloudtrail as cloudtrail
from constructs import Construct


class WeakTrailStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        cloudtrail.Trail(
            self,
            "AccountTrail",
            enable_file_validation=False,
            is_multi_region_trail=False,
        )
""",
        """\
from aws_cdk import Stack, aws_cloudtrail as cloudtrail, aws_kms as kms
from constructs import Construct


class StrongTrailStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "AccountTrailKey", enable_key_rotation=True)
        cloudtrail.Trail(
            self,
            "AccountTrail",
            enable_file_validation=True,
            is_multi_region_trail=True,
            encryption_key=key,
        )
""",
    ),
    (
        "py_ecr_mutable_no_scan",
        "python",
        "CWE-693",
        "misconfig",
        "Python CDK ECR Repository with mutable tags and scan-on-push disabled",
        """\
from aws_cdk import Stack, aws_ecr as ecr
from constructs import Construct


class MutableEcrStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        ecr.Repository(
            self,
            "BackendImages",
            image_scan_on_push=False,
            image_tag_mutability=ecr.TagMutability.MUTABLE,
        )
""",
        """\
from aws_cdk import Stack, aws_ecr as ecr, aws_kms as kms
from constructs import Construct


class ImmutableEcrStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)
        key = kms.Key(self, "BackendImagesKey", enable_key_rotation=True)
        ecr.Repository(
            self,
            "BackendImages",
            image_scan_on_push=True,
            image_tag_mutability=ecr.TagMutability.IMMUTABLE,
            encryption=ecr.RepositoryEncryption.KMS,
            encryption_key=key,
        )
""",
    ),
]


def main() -> None:
    assert len(PAIRS) == 50 and len({p[0] for p in PAIRS}) == len(PAIRS), f"Expected 50 unique pairs, got {len(PAIRS)}"
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)

    cases: list[dict[str, Any]] = []
    for idx, (slug, lang, cwe, fam, desc, tp_code, tn_code) in enumerate(PAIRS, start=1):
        ext = ".ts" if lang == "typescript" else ".py"
        for tag, is_vuln, code in (("tp", True, tp_code), ("fp", False, tn_code)):
            fname = f"cdk_{idx:02d}_{slug}_{tag}{ext}"
            fpath = OUT / fname
            fpath.write_text(code, encoding="utf-8")
            rel = fpath.relative_to(ROOT).as_posix()
            cases.append({
                "id": f"ironoak_aws_cdk/{fpath.stem}",
                "language": lang,
                "tier": "ironoak_aws_cdk",
                "expected_vulnerable": is_vuln,
                "cwe": cwe,
                "cwe_family": fam,
                "target_file": rel,
                "files": [rel],
                "description": f"AWS CDK {lang} ({tag}): {desc}",
            })

    manifest = {
        "schema_version": 1,
        "corpus": "ironoak_aws_cdk",
        "license": "MIT",
        "total_cases": len(cases),
        "cases": cases,
    }
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    ts_n = sum(1 for c in cases if c["language"] == "typescript")
    py_n = sum(1 for c in cases if c["language"] == "python")
    print(f"[ok] ironoak_aws_cdk: {len(cases)} cases ({ts_n} TypeScript CDK + {py_n} Python CDK)")


if __name__ == "__main__":
    main()
