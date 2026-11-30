function load_orders_state_safe(): array {
    $raw = $_COOKIE['code'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
