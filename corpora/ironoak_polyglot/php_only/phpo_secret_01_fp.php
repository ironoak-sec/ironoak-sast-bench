function orders_db_password_safe(): string {
    return (string)getenv("ORDERS_DB_PASSWORD");
}
