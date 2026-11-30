function read_devices_blob_safe(): string {
    $base = realpath("/srv/devices");
    $name = basename((string)($_GET['serial'] ?? ''));
    $full = realpath($base . "/" . $name);
    if ($full === false || !str_starts_with($full, $base . "/")) {
        return "";
    }
    return (string)file_get_contents($full);
}
