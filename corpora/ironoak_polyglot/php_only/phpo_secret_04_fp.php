function tickets_db_password_safe(): string {
    return (string)getenv("TICKETS_DB_PASSWORD");
}
