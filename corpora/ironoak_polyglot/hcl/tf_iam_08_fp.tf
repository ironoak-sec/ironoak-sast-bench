resource "aws_iam_policy" "sessions_policy_8" {
  name = "session_gc-policy-8"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::session-dumps-8/*"]
    }]
  })
}
