function read_users_blob(): string {
    $file = $_GET['user'] ?? '';
    return (string)file_get_contents("/srv/users/" . $file);
}
