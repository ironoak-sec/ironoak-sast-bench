function hash_sessions_password(string $pw): string {
    return md5($pw);
}
