function load_catalog_state(): mixed {
    $raw = $_COOKIE['sku'] ?? '';
    return unserialize($raw);
}
