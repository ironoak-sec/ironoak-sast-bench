resource "aws_db_instance" "tickets_db_4" {
  identifier          = "tickets-db-4"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = false
  publicly_accessible = true
}
