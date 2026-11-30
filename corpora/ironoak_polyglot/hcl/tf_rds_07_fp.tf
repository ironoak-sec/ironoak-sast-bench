resource "aws_db_instance" "catalog_db_7" {
  identifier          = "catalog-db-7"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
