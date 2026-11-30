resource "aws_security_group" "sessions_admin_8" {
  name        = "sessions-admin-8"
  description = "Bastion-only SSH access for sessions"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.8.0/24"]
  }
}
