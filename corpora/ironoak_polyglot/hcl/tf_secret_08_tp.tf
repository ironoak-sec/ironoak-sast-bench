resource "aws_db_instance" "sessions_cred_8" {
  identifier        = "sessions-cred-8"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_sessions"
  password          = "SuperSecretProdPass_sessions_08!"
}
