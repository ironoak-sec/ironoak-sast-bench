function run_webhooks_cmd_safe(): string {
    $allowed = ['a' => 'events.internal', 'b' => 'alt.events.internal'];
    $key = $_POST['hook'] ?? 'a';
    $host = $allowed[$key] ?? 'events.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
