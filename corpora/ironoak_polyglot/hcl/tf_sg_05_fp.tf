resource "aws_security_group" "shipments_admin_5" {
  name        = "shipments-admin-5"
  description = "Bastion-only SSH access for shipments"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.5.0/24"]
  }
}
