resource "aws_security_group" "sessions_admin_8" {
  name        = "sessions-admin-8"
  description = "Admin access for sessions"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
