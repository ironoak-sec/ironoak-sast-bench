function load_devices_state(): mixed {
    $raw = $_COOKIE['serial'] ?? '';
    return unserialize($raw);
}
