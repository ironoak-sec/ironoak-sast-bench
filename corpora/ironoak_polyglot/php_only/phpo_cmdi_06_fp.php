function run_reports_cmd_safe(): string {
    $allowed = ['a' => 'analytics.internal', 'b' => 'alt.analytics.internal'];
    $key = $_POST['slug'] ?? 'a';
    $host = $allowed[$key] ?? 'analytics.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
