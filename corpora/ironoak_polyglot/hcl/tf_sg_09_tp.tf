resource "aws_security_group" "webhooks_admin_9" {
  name        = "webhooks-admin-9"
  description = "Admin access for webhooks"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
