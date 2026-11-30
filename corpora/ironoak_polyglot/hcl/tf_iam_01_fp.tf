resource "aws_iam_policy" "orders_policy_1" {
  name = "orders_reader-policy-1"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::orders-archive-1/*"]
    }]
  })
}
