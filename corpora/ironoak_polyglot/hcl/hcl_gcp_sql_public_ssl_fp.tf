resource "google_sql_database_instance" "orders" {
  name             = "orders-sql"
  database_version = "POSTGRES_15"
  settings {
    tier = "db-f1-micro"
    ip_configuration {
      ipv4_enabled = false
      require_ssl  = true
    }
  }
}
