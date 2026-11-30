function load_catalog_state_safe(): array {
    $raw = $_COOKIE['sku'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
