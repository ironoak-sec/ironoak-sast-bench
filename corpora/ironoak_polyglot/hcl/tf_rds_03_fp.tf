resource "aws_db_instance" "invoices_db_3" {
  identifier          = "invoices-db-3"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
