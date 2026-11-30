resource "google_sql_database_instance" "orders" {
  name             = "orders-sql"
  database_version = "POSTGRES_15"
  settings {
    tier = "db-f1-micro"
    ip_configuration {
      ipv4_enabled = true
      require_ssl  = false
      authorized_networks {
        value = "0.0.0.0/0"
      }
    }
  }
}
