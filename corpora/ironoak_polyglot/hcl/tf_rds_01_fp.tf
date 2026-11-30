resource "aws_db_instance" "orders_db_1" {
  identifier          = "orders-db-1"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
