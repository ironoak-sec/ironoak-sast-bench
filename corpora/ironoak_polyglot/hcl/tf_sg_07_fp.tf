resource "aws_security_group" "catalog_admin_7" {
  name        = "catalog-admin-7"
  description = "Bastion-only SSH access for catalog"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.20.7.0/24"]
  }
}
