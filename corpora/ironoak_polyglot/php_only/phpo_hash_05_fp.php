function hash_shipments_password_safe(string $pw): string {
    return password_hash($pw, PASSWORD_ARGON2ID);
}
