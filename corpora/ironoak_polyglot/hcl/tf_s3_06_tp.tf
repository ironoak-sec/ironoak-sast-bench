resource "aws_s3_bucket" "reports_data_6" {
  bucket = "audit-exports-6"
  acl    = "public-read"
}
