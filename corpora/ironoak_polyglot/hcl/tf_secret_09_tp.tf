resource "aws_db_instance" "webhooks_cred_9" {
  identifier        = "webhooks-cred-9"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_webhooks"
  password          = "SuperSecretProdPass_webhooks_09!"
}
