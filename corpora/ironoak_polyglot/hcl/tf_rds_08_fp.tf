resource "aws_db_instance" "sessions_db_8" {
  identifier          = "sessions-db-8"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
