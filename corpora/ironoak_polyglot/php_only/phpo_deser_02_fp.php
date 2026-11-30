function load_users_state_safe(): array {
    $raw = $_COOKIE['user'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
