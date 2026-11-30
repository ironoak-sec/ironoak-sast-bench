resource "aws_security_group" "invoices_admin_3" {
  name        = "invoices-admin-3"
  description = "Admin access for invoices"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
