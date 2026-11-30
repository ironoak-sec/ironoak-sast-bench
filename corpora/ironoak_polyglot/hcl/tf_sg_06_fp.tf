resource "aws_security_group" "reports_admin_6" {
  name        = "reports-admin-6"
  description = "Bastion-only SSH access for reports"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.6.0/24"]
  }
}
