resource "aws_s3_bucket" "sessions_data_8" {
  bucket = "session-dumps-8"
  acl    = "public-read"
}
