function catalog_db_password_safe(): string {
    return (string)getenv("CATALOG_DB_PASSWORD");
}
