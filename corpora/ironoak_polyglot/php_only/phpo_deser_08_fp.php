function load_sessions_state_safe(): array {
    $raw = $_COOKIE['sid'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
