resource "aws_security_group" "devices_admin_10" {
  name        = "devices-admin-10"
  description = "Admin access for devices"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
