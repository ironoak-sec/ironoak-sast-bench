function run_devices_cmd(): string {
    $target = $_POST['serial'] ?? '';
    return (string)shell_exec("dig " . $target);
}
