package com.acme.cloud

class AwsStorageSafeConfig {
    val awsAccessKeyId: String = System.getenv("AWS_ACCESS_KEY_ID") ?: ""
    val awsSecretAccessKey: String = System.getenv("AWS_SECRET_ACCESS_KEY") ?: ""
    val region: String = System.getenv("AWS_REGION") ?: "us-east-1"
}
