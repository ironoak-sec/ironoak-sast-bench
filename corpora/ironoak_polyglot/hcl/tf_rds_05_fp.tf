resource "aws_db_instance" "shipments_db_5" {
  identifier          = "shipments-db-5"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
