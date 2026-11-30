function hash_webhooks_password(string $pw): string {
    return md5($pw);
}
