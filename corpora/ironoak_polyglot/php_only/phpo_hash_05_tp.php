function hash_shipments_password(string $pw): string {
    return md5($pw);
}
