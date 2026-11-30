function shipments_db_password_safe(): string {
    return (string)getenv("SHIPMENTS_DB_PASSWORD");
}
