resource "aws_db_instance" "tickets_cred_4" {
  identifier        = "tickets-cred-4"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_tickets"
  password          = "SuperSecretProdPass_tickets_04!"
}
