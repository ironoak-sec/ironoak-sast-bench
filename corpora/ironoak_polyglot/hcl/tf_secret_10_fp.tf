variable "devices_db_password" {
  type      = string
  sensitive = true
}

resource "aws_db_instance" "devices_cred_10" {
  identifier        = "devices-cred-10"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_devices"
  password          = var.devices_db_password
}
