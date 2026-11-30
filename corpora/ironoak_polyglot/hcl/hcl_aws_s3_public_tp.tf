resource "aws_s3_bucket" "exports" {
  bucket = "corp-audit-exports"
  acl    = "public-read"
}
