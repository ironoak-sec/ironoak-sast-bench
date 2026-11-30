function read_catalog_blob(): string {
    $file = $_GET['sku'] ?? '';
    return (string)file_get_contents("/srv/catalog/" . $file);
}
