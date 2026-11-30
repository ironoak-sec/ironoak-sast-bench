function read_reports_blob_safe(): string {
    $base = realpath("/srv/reports");
    $name = basename((string)($_GET['slug'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
