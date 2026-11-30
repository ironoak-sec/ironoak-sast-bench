resource "aws_s3_bucket" "users_data_2" {
  bucket = "user-avatars-2"
  acl    = "public-read"
}
