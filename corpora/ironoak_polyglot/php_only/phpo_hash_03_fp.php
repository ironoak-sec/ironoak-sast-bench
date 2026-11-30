function hash_invoices_password_safe(string $pw): string {
    return password_hash($pw, PASSWORD_ARGON2ID);
}
