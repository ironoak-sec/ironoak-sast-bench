function run_sessions_cmd_safe(): string {
    $allowed = ['a' => 'auth.internal', 'b' => 'alt.auth.internal'];
    $key = $_POST['sid'] ?? 'a';
    $host = $allowed[$key] ?? 'auth.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
