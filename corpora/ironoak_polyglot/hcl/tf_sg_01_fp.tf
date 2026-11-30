resource "aws_security_group" "orders_admin_1" {
  name        = "orders-admin-1"
  description = "Bastion-only SSH access for orders"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.1.0/24"]
  }
}
