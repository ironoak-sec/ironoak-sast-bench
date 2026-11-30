function run_orders_cmd_safe(): string {
    $allowed = ['a' => 'billing.internal', 'b' => 'alt.billing.internal'];
    $key = $_POST['code'] ?? 'a';
    $host = $allowed[$key] ?? 'billing.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
