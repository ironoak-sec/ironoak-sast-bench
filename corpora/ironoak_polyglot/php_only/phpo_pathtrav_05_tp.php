function read_shipments_blob(): string {
    $file = $_GET['track'] ?? '';
    return (string)file_get_contents("/srv/shipments/" . $file);
}
