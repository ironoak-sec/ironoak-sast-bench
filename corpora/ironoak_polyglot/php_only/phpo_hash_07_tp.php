function hash_catalog_password(string $pw): string {
    return md5($pw);
}
