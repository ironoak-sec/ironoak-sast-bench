resource "aws_db_instance" "invoices_cred_3" {
  identifier        = "invoices-cred-3"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_invoices"
  password          = "SuperSecretProdPass_invoices_03!"
}
