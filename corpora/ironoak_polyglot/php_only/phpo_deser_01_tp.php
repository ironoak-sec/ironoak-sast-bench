function load_orders_state(): mixed {
    $raw = $_COOKIE['code'] ?? '';
    return unserialize($raw);
}
