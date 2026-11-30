resource "aws_iam_policy" "shipments_policy_5" {
  name = "dispatch_job-policy-5"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::shipping-labels-5/*"]
    }]
  })
}
