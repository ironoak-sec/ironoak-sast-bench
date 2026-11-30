function run_users_cmd_safe(): string {
    $allowed = ['a' => 'identity.internal', 'b' => 'alt.identity.internal'];
    $key = $_POST['user'] ?? 'a';
    $host = $allowed[$key] ?? 'identity.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
