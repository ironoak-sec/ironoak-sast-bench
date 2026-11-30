function read_reports_blob(): string {
    $file = $_GET['slug'] ?? '';
    return (string)file_get_contents("/srv/reports/" . $file);
}
