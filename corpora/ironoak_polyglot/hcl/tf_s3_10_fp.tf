resource "aws_s3_bucket" "devices_data_10" {
  bucket = "firmware-bins-10"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "devices_block_10" {
  bucket                  = aws_s3_bucket.devices_data_10.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
