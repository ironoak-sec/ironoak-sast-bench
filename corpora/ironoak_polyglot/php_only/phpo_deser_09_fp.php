function load_webhooks_state_safe(): array {
    $raw = $_COOKIE['hook'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
