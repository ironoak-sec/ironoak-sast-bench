function hash_reports_password(string $pw): string {
    return md5($pw);
}
