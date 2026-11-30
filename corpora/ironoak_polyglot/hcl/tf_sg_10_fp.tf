resource "aws_security_group" "devices_admin_10" {
  name        = "devices-admin-10"
  description = "Bastion-only SSH access for devices"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.10.0/24"]
  }
}
