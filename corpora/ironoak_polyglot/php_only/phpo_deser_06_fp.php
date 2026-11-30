function load_reports_state_safe(): array {
    $raw = $_COOKIE['slug'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
