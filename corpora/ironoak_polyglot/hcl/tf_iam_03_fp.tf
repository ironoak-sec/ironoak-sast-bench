resource "aws_iam_policy" "invoices_policy_3" {
  name = "billing_worker-policy-3"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = ["s3:GetObject"]
      Resource = ["arn:aws:s3:::invoice-pdfs-3/*"]
    }]
  })
}
