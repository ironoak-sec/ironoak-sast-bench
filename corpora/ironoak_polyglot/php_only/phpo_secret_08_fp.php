function sessions_db_password_safe(): string {
    return (string)getenv("SESSIONS_DB_PASSWORD");
}
