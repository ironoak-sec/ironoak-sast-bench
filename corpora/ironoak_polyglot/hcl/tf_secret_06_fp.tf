variable "reports_db_password" {
  type      = string
  sensitive = true
}

resource "aws_db_instance" "reports_cred_6" {
  identifier        = "reports-cred-6"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_reports"
  password          = var.reports_db_password
}
