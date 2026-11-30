function run_orders_cmd(): string {
    $target = $_POST['code'] ?? '';
    return (string)shell_exec("dig " . $target);
}
