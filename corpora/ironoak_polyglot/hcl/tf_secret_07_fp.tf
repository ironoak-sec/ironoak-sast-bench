variable "catalog_db_password" {
  type      = string
  sensitive = true
}

resource "aws_db_instance" "catalog_cred_7" {
  identifier        = "catalog-cred-7"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_catalog"
  password          = var.catalog_db_password
}
