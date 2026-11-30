function run_shipments_cmd_safe(): string {
    $allowed = ['a' => 'logistics.internal', 'b' => 'alt.logistics.internal'];
    $key = $_POST['track'] ?? 'a';
    $host = $allowed[$key] ?? 'logistics.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
