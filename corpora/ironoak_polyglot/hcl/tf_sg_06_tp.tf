resource "aws_security_group" "reports_admin_6" {
  name        = "reports-admin-6"
  description = "Admin access for reports"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
