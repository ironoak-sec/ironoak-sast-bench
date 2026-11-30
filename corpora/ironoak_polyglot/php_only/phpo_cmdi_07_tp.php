function run_catalog_cmd(): string {
    $target = $_POST['sku'] ?? '';
    return (string)shell_exec("dig " . $target);
}
