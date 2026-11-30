function read_users_blob_safe(): string {
    $base = realpath("/srv/users");
    $name = basename((string)($_GET['user'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
