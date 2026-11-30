resource "aws_iam_policy" "reports_policy_6" {
  name = "report_runner-policy-6"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::audit-exports-6/*"]
    }]
  })
}
