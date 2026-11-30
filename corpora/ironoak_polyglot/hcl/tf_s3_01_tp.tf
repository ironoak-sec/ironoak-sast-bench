resource "aws_s3_bucket" "orders_data_1" {
  bucket = "orders-archive-1"
  acl    = "public-read"
}
