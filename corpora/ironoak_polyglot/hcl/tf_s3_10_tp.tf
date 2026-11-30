resource "aws_s3_bucket" "devices_data_10" {
  bucket = "firmware-bins-10"
  acl    = "public-read"
}
