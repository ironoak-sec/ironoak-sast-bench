function run_invoices_cmd(): string {
    $target = $_POST['inv'] ?? '';
    return (string)shell_exec("dig " . $target);
}
