function hash_devices_password(string $pw): string {
    return md5($pw);
}
