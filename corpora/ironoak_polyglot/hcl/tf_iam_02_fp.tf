resource "aws_iam_policy" "users_policy_2" {
  name = "accounts_svc-policy-2"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::user-avatars-2/*"]
    }]
  })
}
