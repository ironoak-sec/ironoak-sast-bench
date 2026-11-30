resource "aws_iam_policy" "devices_policy_10" {
  name = "fleet_updater-policy-10"
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect   = "Allow"
      Action   = "*"
      Resource = "*"
    }]
  })
}
