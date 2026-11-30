function run_sessions_cmd(): string {
    $target = $_POST['sid'] ?? '';
    return (string)shell_exec("dig " . $target);
}
