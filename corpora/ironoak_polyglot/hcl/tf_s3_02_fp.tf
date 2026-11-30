resource "aws_s3_bucket" "users_data_2" {
  bucket = "user-avatars-2"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "users_block_2" {
  bucket                  = aws_s3_bucket.users_data_2.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
