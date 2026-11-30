function run_users_cmd(): string {
    $target = $_POST['user'] ?? '';
    return (string)shell_exec("dig " . $target);
}
