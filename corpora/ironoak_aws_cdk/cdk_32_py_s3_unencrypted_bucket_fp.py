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
