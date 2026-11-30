function read_webhooks_blob_safe(): string {
    $base = realpath("/srv/webhooks");
    $name = basename((string)($_GET['hook'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
