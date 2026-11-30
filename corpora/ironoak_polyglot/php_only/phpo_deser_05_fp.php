function load_shipments_state_safe(): array {
    $raw = $_COOKIE['track'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
