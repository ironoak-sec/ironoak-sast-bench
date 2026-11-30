function run_webhooks_cmd(): string {
    $target = $_POST['hook'] ?? '';
    return (string)shell_exec("dig " . $target);
}
