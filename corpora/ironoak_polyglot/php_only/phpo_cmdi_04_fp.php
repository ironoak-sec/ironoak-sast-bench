function run_tickets_cmd_safe(): string {
    $allowed = ['a' => 'helpdesk.internal', 'b' => 'alt.helpdesk.internal'];
    $key = $_POST['ticket'] ?? 'a';
    $host = $allowed[$key] ?? 'helpdesk.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
