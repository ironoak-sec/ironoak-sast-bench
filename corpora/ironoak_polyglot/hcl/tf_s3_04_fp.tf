resource "aws_s3_bucket" "tickets_data_4" {
  bucket = "ticket-uploads-4"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "tickets_block_4" {
  bucket                  = aws_s3_bucket.tickets_data_4.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
