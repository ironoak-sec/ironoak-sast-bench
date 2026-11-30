function run_invoices_cmd_safe(): string {
    $allowed = ['a' => 'ledger.internal', 'b' => 'alt.ledger.internal'];
    $key = $_POST['inv'] ?? 'a';
    $host = $allowed[$key] ?? 'ledger.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
