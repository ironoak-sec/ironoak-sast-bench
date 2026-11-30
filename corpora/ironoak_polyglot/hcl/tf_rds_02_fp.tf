resource "aws_db_instance" "users_db_2" {
  identifier          = "users-db-2"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
