function hash_devices_password_safe(string $pw): string {
    return password_hash($pw, PASSWORD_ARGON2ID);
}
