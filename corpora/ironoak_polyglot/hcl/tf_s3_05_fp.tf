resource "aws_s3_bucket" "shipments_data_5" {
  bucket = "shipping-labels-5"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "shipments_block_5" {
  bucket                  = aws_s3_bucket.shipments_data_5.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
