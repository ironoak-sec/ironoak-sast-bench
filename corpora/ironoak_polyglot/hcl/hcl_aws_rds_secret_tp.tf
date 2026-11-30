resource "aws_db_instance" "users" {
  identifier        = "users-db"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "dbadmin"
  password          = "HardcodedRdsMasterPass99!"
}
