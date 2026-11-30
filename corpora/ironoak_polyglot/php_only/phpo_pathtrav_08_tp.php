function read_sessions_blob(): string {
    $file = $_GET['sid'] ?? '';
    return (string)file_get_contents("/srv/sessions/" . $file);
}
