resource "aws_security_group" "users_admin_2" {
  name        = "users-admin-2"
  description = "Admin access for users"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
