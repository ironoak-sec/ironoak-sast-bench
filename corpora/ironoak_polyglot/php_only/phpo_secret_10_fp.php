function devices_db_password_safe(): string {
    return (string)getenv("DEVICES_DB_PASSWORD");
}
