function run_catalog_cmd_safe(): string {
    $allowed = ['a' => 'catalog.internal', 'b' => 'alt.catalog.internal'];
    $key = $_POST['sku'] ?? 'a';
    $host = $allowed[$key] ?? 'catalog.internal';
    return (string)shell_exec("dig " . escapeshellarg($host));
}
