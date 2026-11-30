function read_orders_blob(): string {
    $file = $_GET['code'] ?? '';
    return (string)file_get_contents("/srv/orders/" . $file);
}
