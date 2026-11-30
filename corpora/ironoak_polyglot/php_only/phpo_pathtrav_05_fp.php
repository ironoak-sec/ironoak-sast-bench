function read_shipments_blob_safe(): string {
    $base = realpath("/srv/shipments");
    $name = basename((string)($_GET['track'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
