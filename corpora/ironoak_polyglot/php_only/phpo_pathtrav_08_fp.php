function read_sessions_blob_safe(): string {
    $base = realpath("/srv/sessions");
    $name = basename((string)($_GET['sid'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
