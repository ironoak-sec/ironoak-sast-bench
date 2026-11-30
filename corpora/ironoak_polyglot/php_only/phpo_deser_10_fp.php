function load_devices_state_safe(): array {
    $raw = $_COOKIE['serial'] ?? '{}';
    $decoded = json_decode($raw, true);
    return is_array($decoded) ? $decoded : [];
}
