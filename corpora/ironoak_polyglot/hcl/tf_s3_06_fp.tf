resource "aws_s3_bucket" "reports_data_6" {
  bucket = "audit-exports-6"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "reports_block_6" {
  bucket                  = aws_s3_bucket.reports_data_6.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
