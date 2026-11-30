function load_tickets_state_safe(): array {
    $raw = $_COOKIE['ticket'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
