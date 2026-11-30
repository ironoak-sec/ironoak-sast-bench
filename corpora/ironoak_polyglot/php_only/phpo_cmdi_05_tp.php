function run_shipments_cmd(): string {
    $target = $_POST['track'] ?? '';
    return (string)shell_exec("dig " . $target);
}
