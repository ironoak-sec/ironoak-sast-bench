resource "aws_iam_policy" "catalog_policy_7" {
  name = "catalog_sync-policy-7"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::product-media-7/*"]
    }]
  })
}
