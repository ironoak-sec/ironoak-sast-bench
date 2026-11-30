function read_catalog_blob_safe(): string {
    $base = realpath("/srv/catalog");
    $name = basename((string)($_GET['sku'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
