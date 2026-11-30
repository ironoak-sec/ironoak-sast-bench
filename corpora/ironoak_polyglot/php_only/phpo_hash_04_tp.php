function hash_tickets_password(string $pw): string {
    return md5($pw);
}
