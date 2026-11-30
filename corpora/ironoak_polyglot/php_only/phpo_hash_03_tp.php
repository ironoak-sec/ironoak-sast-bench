function hash_invoices_password(string $pw): string {
    return md5($pw);
}
