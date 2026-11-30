function read_webhooks_blob(): string {
    $file = $_GET['hook'] ?? '';
    return (string)file_get_contents("/srv/webhooks/" . $file);
}
