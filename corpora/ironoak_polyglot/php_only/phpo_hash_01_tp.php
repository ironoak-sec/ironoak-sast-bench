function hash_orders_password(string $pw): string {
    return md5($pw);
}
