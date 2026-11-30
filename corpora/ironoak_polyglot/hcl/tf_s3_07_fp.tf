resource "aws_s3_bucket" "catalog_data_7" {
  bucket = "product-media-7"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "catalog_block_7" {
  bucket                  = aws_s3_bucket.catalog_data_7.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
