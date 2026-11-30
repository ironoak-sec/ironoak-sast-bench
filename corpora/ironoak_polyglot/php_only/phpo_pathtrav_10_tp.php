function read_devices_blob(): string {
    $file = $_GET['serial'] ?? '';
    return (string)file_get_contents("/srv/devices/" . $file);
}
