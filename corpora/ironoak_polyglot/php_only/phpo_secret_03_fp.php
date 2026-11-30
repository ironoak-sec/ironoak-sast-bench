function invoices_db_password_safe(): string {
    return (string)getenv("INVOICES_DB_PASSWORD");
}
