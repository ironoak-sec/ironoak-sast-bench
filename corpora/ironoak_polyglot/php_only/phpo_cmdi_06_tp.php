function run_reports_cmd(): string {
    $target = $_POST['slug'] ?? '';
    return (string)shell_exec("dig " . $target);
}
