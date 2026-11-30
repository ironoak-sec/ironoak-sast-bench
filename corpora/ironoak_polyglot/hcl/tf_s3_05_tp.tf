resource "aws_s3_bucket" "shipments_data_5" {
  bucket = "shipping-labels-5"
  acl    = "public-read"
}
