variable "orders_db_password" {
  type      = string
  sensitive = true
}

resource "aws_db_instance" "orders_cred_1" {
  identifier        = "orders-cred-1"
  engine            = "postgres"
  instance_class    = "db.t3.micro"
  storage_encrypted = true
  username          = "admin_orders"
  password          = var.orders_db_password
}
