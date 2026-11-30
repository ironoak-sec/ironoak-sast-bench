variable "webhooks_db_password" {
  type      = string
  sensitive = true
}

resource "aws_db_instance" "webhooks_cred_9" {
  identifier        = "webhooks-cred-9"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_webhooks"
  password          = var.webhooks_db_password
}
