resource "aws_security_group" "tickets_admin_4" {
  name        = "tickets-admin-4"
  description = "Bastion-only SSH access for tickets"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.4.0/24"]
  }
}
