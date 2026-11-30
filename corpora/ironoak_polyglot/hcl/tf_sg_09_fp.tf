resource "aws_security_group" "webhooks_admin_9" {
  name        = "webhooks-admin-9"
  description = "Bastion-only SSH access for webhooks"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.9.0/24"]
  }
}
