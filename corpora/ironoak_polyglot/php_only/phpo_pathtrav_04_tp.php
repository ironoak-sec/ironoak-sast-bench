function read_tickets_blob(): string {
    $file = $_GET['ticket'] ?? '';
    return (string)file_get_contents("/srv/tickets/" . $file);
}
