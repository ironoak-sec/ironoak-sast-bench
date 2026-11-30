variable "shipments_db_password" {
  type      = string
  sensitive = true
}

resource "aws_db_instance" "shipments_cred_5" {
  identifier        = "shipments-cred-5"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_shipments"
  password          = var.shipments_db_password
}
