function run_devices_cmd_safe(): string {
    $allowed = ['a' => 'telemetry.internal', 'b' => 'alt.telemetry.internal'];
    $key = $_POST['serial'] ?? 'a';
    $host = $allowed[$key] ?? 'telemetry.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
