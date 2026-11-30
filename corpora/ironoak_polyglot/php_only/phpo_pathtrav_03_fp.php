function read_invoices_blob_safe(): string {
    $base = realpath("/srv/invoices");
    $name = basename((string)($_GET['inv'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
