function read_orders_blob_safe(): string {
    $base = realpath("/srv/orders");
    $name = basename((string)($_GET['code'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
