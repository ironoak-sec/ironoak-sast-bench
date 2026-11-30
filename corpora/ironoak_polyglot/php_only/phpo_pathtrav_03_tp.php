function read_invoices_blob(): string {
    $file = $_GET['inv'] ?? '';
    return (string)file_get_contents("/srv/invoices/" . $file);
}
