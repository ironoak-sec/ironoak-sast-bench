resource "aws_security_group" "users_admin_2" {
  name        = "users-admin-2"
  description = "Bastion-only SSH access for users"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.2.0/24"]
  }
}
