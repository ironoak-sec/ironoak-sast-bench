resource "aws_iam_policy" "tickets_policy_4" {
  name = "support_agent-policy-4"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::ticket-uploads-4/*"]
    }]
  })
}
