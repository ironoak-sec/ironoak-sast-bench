function read_tickets_blob_safe(): string {
    $base = realpath("/srv/tickets");
    $name = basename((string)($_GET['ticket'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
