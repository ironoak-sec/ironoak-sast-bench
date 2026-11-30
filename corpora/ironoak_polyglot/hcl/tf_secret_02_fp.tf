variable "users_db_password" {
  type      = string
  sensitive = true
}

resource "aws_db_instance" "users_cred_2" {
  identifier        = "users-cred-2"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_users"
  password          = var.users_db_password
}
