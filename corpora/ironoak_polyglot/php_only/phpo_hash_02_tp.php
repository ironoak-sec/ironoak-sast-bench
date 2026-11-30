function hash_users_password(string $pw): string {
    return md5($pw);
}
