resource "aws_s3_bucket" "invoices_data_3" {
  bucket = "invoice-pdfs-3"
  acl    = "public-read"
}
