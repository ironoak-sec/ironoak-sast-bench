function reports_db_password_safe(): string {
    return (string)getenv("REPORTS_DB_PASSWORD");
}
