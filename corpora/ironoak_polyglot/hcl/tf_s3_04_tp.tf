resource "aws_s3_bucket" "tickets_data_4" {
  bucket = "ticket-uploads-4"
  acl    = "public-read"
}
