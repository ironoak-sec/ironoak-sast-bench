resource "aws_db_instance" "devices_db_10" {
  identifier          = "devices-db-10"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = false
  publicly_accessible = true
}
