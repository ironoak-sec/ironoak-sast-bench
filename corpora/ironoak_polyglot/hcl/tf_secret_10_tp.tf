resource "aws_db_instance" "devices_cred_10" {
  identifier        = "devices-cred-10"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_devices"
  password          = "SuperSecretProdPass_devices_10!"
}
