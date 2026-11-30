function load_tickets_state(): mixed {
    $raw = $_COOKIE['ticket'] ?? '';
    return unserialize($raw);
}
