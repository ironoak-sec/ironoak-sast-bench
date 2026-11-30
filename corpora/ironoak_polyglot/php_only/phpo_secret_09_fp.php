function webhooks_db_password_safe(): string {
    return (string)getenv("WEBHOOKS_DB_PASSWORD");
}
