resource "aws_s3_bucket" "sessions_data_8" {
  bucket = "session-dumps-8"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "sessions_block_8" {
  bucket                  = aws_s3_bucket.sessions_data_8.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
