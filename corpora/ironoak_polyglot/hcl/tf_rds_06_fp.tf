resource "aws_db_instance" "reports_db_6" {
  identifier          = "reports-db-6"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
