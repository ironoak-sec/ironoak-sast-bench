function users_db_password_safe(): string {
    return (string)getenv("USERS_DB_PASSWORD");
}
