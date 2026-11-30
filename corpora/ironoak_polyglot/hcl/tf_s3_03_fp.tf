resource "aws_s3_bucket" "invoices_data_3" {
  bucket = "invoice-pdfs-3"
  acl    = "private"
}

resource "aws_s3_bucket_public_access_block" "invoices_block_3" {
  bucket                  = aws_s3_bucket.invoices_data_3.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
