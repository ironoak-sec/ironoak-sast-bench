resource "aws_iam_policy" "webhooks_policy_9" {
  name = "webhook_relay-policy-9"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::webhook-dlq-9/*"]
    }]
  })
}
