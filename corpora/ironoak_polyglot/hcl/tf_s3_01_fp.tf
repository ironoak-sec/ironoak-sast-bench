resource "aws_s3_bucket" "orders_data_1" {
  bucket = "orders-archive-1"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "orders_block_1" {
  bucket                  = aws_s3_bucket.orders_data_1.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
