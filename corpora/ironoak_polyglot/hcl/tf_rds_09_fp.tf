resource "aws_db_instance" "webhooks_db_9" {
  identifier          = "webhooks-db-9"
  engine              = "postgres"
  instance_class      = "db.t3.medium"
  allocated_storage   = 50
  storage_encrypted   = true
  publicly_accessible = false
}
