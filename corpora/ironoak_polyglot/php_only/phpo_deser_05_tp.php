function load_shipments_state(): mixed {
    $raw = $_COOKIE['track'] ?? '';
    return unserialize($raw);
}
