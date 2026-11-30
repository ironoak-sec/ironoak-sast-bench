resource "aws_security_group" "invoices_admin_3" {
  name        = "invoices-admin-3"
  description = "Bastion-only SSH access for invoices"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.3.0/24"]
  }
}
