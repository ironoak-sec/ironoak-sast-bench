function run_tickets_cmd(): string {
    $target = $_POST['ticket'] ?? '';
    return (string)shell_exec("dig " . $target);
}
