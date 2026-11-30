resource "aws_s3_bucket" "webhooks_data_9" {
  bucket = "webhook-dlq-9"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "webhooks_block_9" {
  bucket                  = aws_s3_bucket.webhooks_data_9.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
