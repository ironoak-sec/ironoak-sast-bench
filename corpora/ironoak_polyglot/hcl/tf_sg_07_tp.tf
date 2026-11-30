resource "aws_security_group" "catalog_admin_7" {
  name        = "catalog-admin-7"
  description = "Admin access for catalog"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
